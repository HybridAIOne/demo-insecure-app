// Alt-Krypto im Frontend (absichtlich veraltet)
const crypto = require("crypto");
const fingerprint = crypto.createHash("md5");   // gebrochene Hash-Funktion
const LEGACY_CIPHER = "aes-128-ecb";            // ECB-Modus, unsicher
module.exports = { fingerprint, LEGACY_CIPHER };
