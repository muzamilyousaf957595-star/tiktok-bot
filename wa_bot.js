const { makeWASocket, useMultiFileAuthState, DisconnectReason } = require('@whiskeysockets/baileys');
const readline = require('readline');
const fs = require('fs');

const rl = readline.createInterface({ input: process.stdin, output: process.stdout });
const question = (text) => new Promise((resolve) => rl.question(text, resolve));

let isBotRunning = false;

async function connectToWhatsApp() {
    const { state, saveCreds } = await useMultiFileAuthState('auth_info_baileys');
    const sock = makeWASocket({
        auth: state,
        printQRInTerminal: false,
        browser: ["SienluxBot", "Chrome", "120.0.0.0"]
    });

    // Agar session nahi hai toh pairing code mangay ga
    if (!sock.authState.creds.registered) {
        console.log("\n--- WHATSAPP PAIRING SETUP ---");
        const phoneNumber = await question('Apna WhatsApp number country code ke sath likhein (misal ke tor par 923123456789): ');
        rl.close();
        
        setTimeout(async () => {
            let code = await sock.requestPairingCode(phoneNumber.trim());
            console.log("\n========================================");
            console.log(`🔑 AAPKA PAIRING CODE YEH HAI:  ${code}`);
            console.log("========================================");
            console.log("Apne phone par WhatsApp kholein -> Linked Devices -> Link with phone number instead -> Yeh code wahan enter karein!\n");
        }, 3000);
    }

    sock.ev.on('connection.update', (update) => {
        const { connection, lastDisconnect } = update;
        if (connection === 'open') {
            console.log("\n[SUCCESS] WhatsApp Connected & Command Center Active!\n");
        } else if (connection === 'close') {
            const statusCode = lastDisconnect?.error?.output?.statusCode;
            console.log("[DISCONNECTED] Status code:", statusCode);
            
            if (statusCode !== DisconnectReason.loggedOut) {
                console.log("[RECONNECTING] Reconnecting in 3 seconds...");
                setTimeout(connectToWhatsApp, 3000);
            } else {
                console.log("[LOGGED OUT] Session expired.");
            }
        }
    });

    sock.ev.on('creds.update', saveCreds);

    sock.ev.on('messages.upsert', async (m) => {
        const msg = m.messages[0];
        if (!msg.message) return;
        
        const sender = msg.key.remoteJid;
        const text = (msg.message.conversation || msg.message.extendedTextMessage?.text || "").trim().toLowerCase();

        if (text === "status") {
            const statusText = isBotRunning ? "🟢 *SYSTEM IS RUNNING*" : "🔴 *SYSTEM IS STOPPED*";
            await sock.sendMessage(sender, { text: "📊 *SIENLUX BOT STATUS*\n\n" + statusText });
        } 
        else if (text === "start") {
            isBotRunning = true;
            await sock.sendMessage(sender, { text: "✅ *System Start ho gaya hai!*" });
        } 
        else if (text === "stop") {
            isBotRunning = false;
            await sock.sendMessage(sender, { text: "🛑 *System Stop ho gaya hai!*" });
        }
    });
}

connectToWhatsApp();
