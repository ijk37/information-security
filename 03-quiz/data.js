// ============================================================================
//  Information Security · Quiz Data
//  data.js                  →  TOPICS list, QUIZ_CONFIG, and Module 01 questions
//  data-02.js … data-10.js  →  Modules 02–10
//  data-mixed-1.js … -3.js  →  3 cumulative mixed quizzes
//
//  Question format:
//    { q: "...", options: ["A","B","C","D"], answer: <0-based index>,
//      explain: "why the correct option is correct" }
// ============================================================================

const TOPICS = [
  { id: "01", title: "Cryptography" },
  { id: "02", title: "Hashing, Signatures & PKI" },
  { id: "03", title: "Authentication" },
  { id: "04", title: "Threats & Attacks" },
  { id: "05", title: "Network Security" },
  { id: "06", title: "Malware & Incident Response" },
  { id: "07", title: "Governance & Risk" },
  { id: "08", title: "Security Policies" },
  { id: "09", title: "Access Control & Identity" },
  { id: "10", title: "Security Controls" },
  { id: "mixed-1", title: "Mixed 1 · Foundations & Defenses (Modules 01–06)" },
  { id: "mixed-2", title: "Mixed 2 · Managing Security (Modules 07–10)" },
  { id: "mixed-3", title: "Mixed 3 · Comprehensive Review (All Modules)" },
];

// ── Quiz sizing ─────────────────────────────────────────────────────────────
// Each attempt draws a RANDOM subset of this many questions from the topic
// pool (re-picked on every retry). If a pool is smaller than the configured
// size, the whole pool is used. Override per attempt with a ?n= URL parameter.
const QUIZ_CONFIG = {
  defaultAttempt: 15,        // every module: 15 random questions per attempt
  attempt: {
    "mixed-1": 30,
    "mixed-2": 30,
    "mixed-3": 40,
  },
};

// How many questions a given topic shows per attempt (capped at pool size).
function attemptSizeFor(topicId, poolLen) {
  const cfg = (QUIZ_CONFIG.attempt && QUIZ_CONFIG.attempt[topicId]) || QUIZ_CONFIG.defaultAttempt;
  return Math.min(cfg, poolLen);
}

const QUESTIONS = {};

// ── Module 01 — Cryptography ────────────────────────────────────────────────
QUESTIONS["01"] = [
  { q: "Kerckhoffs's principle says a cryptosystem's security should depend only on:",
    options: ["Keeping the algorithm secret so attackers can't study it", "The secrecy of the key, even if everything else is public", "Preventing anyone from ever intercepting the ciphertext", "Both the key and the algorithm staying confidential"],
    answer: 1, explain: "Security must rest on the secrecy of the KEY alone. Assume the attacker knows the algorithm ('the enemy knows the system')." },
  { q: "In cryptography, the scrambled output that an eavesdropper sees is called the:",
    options: ["Plaintext", "Key", "Ciphertext", "Cipher"],
    answer: 2, explain: "Plaintext goes in, ciphertext comes out. The cipher is the algorithm; the key selects the specific transformation." },
  { q: "What distinguishes symmetric from asymmetric cryptography?",
    options: ["Symmetric uses one shared key; asymmetric uses a public/private key pair", "Symmetric is always slower, because it needs two keys for every message", "Asymmetric uses no keys at all; it relies on secret algorithms instead", "Symmetric can only encrypt text, while asymmetric can encrypt any file"],
    answer: 0, explain: "Symmetric (AES) shares one secret key; asymmetric (RSA, ECC) uses a mathematically linked key pair. Symmetric is far faster." },
  { q: "How many meaningful keys does a Caesar (shift) cipher have?",
    options: ["26!", "25", "256", "2^56"],
    answer: 1, explain: "Only 25 non-trivial shifts exist (26 counting the identity), so brute force is instant." },
  { q: "Decrypt the Caesar ciphertext KHOOR, which was encrypted with a shift of 3.",
    options: ["HELLO", "WORLD", "JGNNQ", "HAPPY"],
    answer: 0, explain: "Shift each letter back by 3: K→H, H→E, O→L, O→L, R→O gives HELLO." },
  { q: "A monoalphabetic substitution cipher has about 4 × 10^26 keys. Why is it still easy to break?",
    options: ["It uses XOR, which cancels out whenever the same key repeats", "Letter frequencies survive encryption, exposing the mapping", "Computers can try all 4 × 10^26 keys in a few seconds", "It can only encrypt digits, so plaintexts are easy to guess"],
    answer: 1, explain: "A huge key space doesn't help if the structure leaks. Each plaintext letter always maps to the same ciphertext letter, so E, T, A… stand out." },
  { q: "Which letter is most frequent in typical English text, the starting point for frequency analysis?",
    options: ["A", "T", "E", "S"],
    answer: 2, explain: "E is the most common English letter (about 12–13%), followed by T, A, O, I, N." },
  { q: "The Vigenère cipher is best described as:",
    options: ["A monoalphabetic substitution with one fixed shift for every letter", "A polyalphabetic cipher using a repeating keyword of shifts", "A block cipher that encrypts the keyword together with each block", "A public-key cipher in which the keyword is the public key"],
    answer: 1, explain: "Each key letter selects a different Caesar shift, so one plaintext letter can encrypt to several ciphertext letters." },
  { q: "What does Kasiski examination recover from a Vigenère ciphertext?",
    options: ["The plaintext directly, by reversing the most common trigrams", "The likely key length, from distances between repeated fragments", "The private key, by factoring distances between repeated words", "The message hash, by comparing repeated ciphertext blocks"],
    answer: 1, explain: "Repeated ciphertext fragments often come from repeated plaintext under the same key position; the distances share the key length as a factor." },
  { q: "Encrypt HELLO with Vigenère key KEY (K=10, E=4, Y=24).",
    options: ["RIJVS", "HELLO", "KEYKE", "RIJLO"],
    answer: 0, explain: "H+10=R, E+4=I, L+24=J, L+10=V, O+4=S gives RIJVS." },
  { q: "One Enigma weakness exploited at Bletchley Park was that:",
    options: ["It used the same 4-bit key every day", "No letter could ever be encrypted to itself", "Its rotors stayed fixed between letters", "It used public keys that anyone could read"],
    answer: 1, explain: "Because no letter could map to itself, codebreakers could rule out crib positions, which drastically cut the search." },
  { q: "What is 1 ⊕ 1 (XOR)?",
    options: ["0", "1", "2", "Undefined"],
    answer: 0, explain: "XOR outputs 1 only when the inputs differ. 1 ⊕ 1 = 0, and x ⊕ k ⊕ k = x, which is why XOR undoes itself." },
  { q: "Compute 1010 ⊕ 0110.",
    options: ["1100", "1110", "0010", "0100"],
    answer: 0, explain: "Bit by bit: 1⊕0=1, 0⊕1=1, 1⊕1=0, 0⊕0=0 gives 1100." },
  { q: "Which requirement is NOT part of the one-time pad's perfect secrecy?",
    options: ["The key is truly random", "The key is at least as long as the message", "The key is never reused", "The algorithm is kept secret"],
    answer: 3, explain: "The OTP algorithm (XOR) is public. Perfect secrecy needs a random, message-length, secret, never-reused key." },
  { q: "Two messages are encrypted with the same one-time pad key K. What does C1 ⊕ C2 equal?",
    options: ["P1 ⊕ P2 ⊕ K", "P1 ⊕ P2", "P1 ⊕ K", "K ⊕ K"],
    answer: 1, explain: "(P1⊕K)⊕(P2⊕K) = P1⊕P2. The key cancels, and crib dragging recovers both plaintexts." },
  { q: "Project VENONA succeeded largely because:",
    options: ["AES had a backdoor planted in its design", "The Soviets reused pages of their one-time pads", "The Soviet RSA keys were far too short", "SHA-1 collisions exposed the Soviet keys"],
    answer: 1, explain: "Pad reuse turned an unbreakable cipher into a breakable one, a lesson that the key-management rules aren't optional." },
  { q: "A stream cipher encrypts data by:",
    options: ["Encrypting fixed 128-bit blocks independently, one by one", "XORing the plaintext with a pseudorandom keystream", "Hashing the plaintext together with a secret key", "Signing each byte with the sender's private key"],
    answer: 1, explain: "Stream ciphers (like ChaCha20) generate a keystream from a key and nonce and XOR it with the data. Never reuse a key/nonce pair." },
  { q: "What is the effective key length of DES?",
    options: ["40 bits", "56 bits", "128 bits", "256 bits"],
    answer: 1, explain: "DES has a 64-bit key field but 8 parity bits, leaving 56 effective bits, brute-forced by the EFF's Deep Crack in 1998." },
  { q: "AES, the standardized form of Rijndael, uses which block size?",
    options: ["64 bits", "128 bits", "256 bits", "Variable, up to 1024 bits"],
    answer: 1, explain: "AES always uses 128-bit blocks; the key can be 128, 192, or 256 bits. (Rijndael itself allowed larger blocks, but the standard fixed the block at 128 bits.)" },
  { q: "Shannon's 'diffusion' means:",
    options: ["Hiding the relationship between the key and the ciphertext", "Spreading each plaintext bit's effect across many ciphertext bits", "Compressing the data first so that repeated patterns take up less room", "Distributing copies of the session key to every authorized user"],
    answer: 1, explain: "Diffusion spreads plaintext influence; confusion obscures the key–ciphertext relationship. Good block ciphers do both every round." },
  { q: "Why is ECB mode considered insecure for most data?",
    options: ["It's too slow for large files because blocks can't be processed in parallel", "Identical plaintext blocks encrypt to identical ciphertext blocks", "It requires a 512-bit key, which few systems can store safely", "Its ciphertext can't be decrypted without the original IV"],
    answer: 1, explain: "The 'ECB penguin': image outlines remain visible because equal blocks encrypt equally. Use GCM or another IV/nonce-based mode." },
  { q: "AES-GCM is preferred in modern protocols because it provides:",
    options: ["Compression plus encryption, so ciphertexts are smaller", "Confidentiality and integrity (authenticated encryption)", "Key exchange between two parties who have never met", "Non-repudiation, because every message is signed"],
    answer: 1, explain: "GCM is an AEAD mode: it encrypts and produces an authentication tag that detects any tampering." },
  { q: "Adding one bit to a key's length does what to brute-force work?",
    options: ["Adds one guess", "Doubles it", "Squares it", "Has no effect"],
    answer: 1, explain: "The key space is 2^n, so each extra bit doubles it. 128-bit AES is 2^72 times harder than 56-bit DES." },
  { q: "RSA's security rests on the difficulty of:",
    options: ["Reversing a hash function such as SHA-256", "Factoring the product of two large primes", "Solving large systems of linear equations", "Computing discrete logarithms on elliptic curves"],
    answer: 1, explain: "Knowing N = p × q, an attacker who could factor N could compute φ(N) and then the private exponent d." },
  { q: "With p = 3 and q = 11, what are N and φ(N)?",
    options: ["N = 33, φ = 20", "N = 14, φ = 20", "N = 33, φ = 33", "N = 30, φ = 10"],
    answer: 0, explain: "N = 3 × 11 = 33; φ(N) = (3−1)(11−1) = 2 × 10 = 20." },
  { q: "To send Bob a confidential message with RSA, Alice encrypts with:",
    options: ["Her own private key", "Her own public key", "Bob's public key", "Bob's private key"],
    answer: 2, explain: "Anyone can encrypt with Bob's PUBLIC key; only Bob's PRIVATE key decrypts." },
  { q: "To digitally sign a document, Alice uses:",
    options: ["Bob's public key", "Her private key", "A shared symmetric key", "Her public key"],
    answer: 1, explain: "Only Alice holds her private key, so a signature made with it can be verified by anyone using her public key." },
  { q: "Hybrid encryption (used by TLS and PGP) combines public-key and symmetric crypto because:",
    options: ["Public-key crypto is fast but insecure, so symmetric crypto double-checks it", "Public-key crypto handles key exchange; fast symmetric crypto encrypts the data", "Symmetric crypto can't encrypt files, so public-key crypto handles all the data", "Combining them avoids the need for any keys to be stored or exchanged"],
    answer: 1, explain: "Asymmetric operations are slow, so they protect only a random session key; AES then encrypts the data." },
  { q: "How many shared symmetric keys are needed so that every pair among 10 users can talk privately?",
    options: ["10", "20", "45", "100"],
    answer: 2, explain: "n(n−1)/2 = 10 × 9 / 2 = 45. Public-key cryptography needs only one key pair per user." },
  { q: "Unauthenticated Diffie–Hellman key exchange is vulnerable to:",
    options: ["Frequency analysis of the public values sent in the clear", "A man-in-the-middle running a separate exchange with each side", "Birthday attacks that find two key exchanges with the same secret", "Rainbow tables built from every possible shared secret"],
    answer: 1, explain: "DH agrees on a key over an open channel but doesn't prove who you're talking to. TLS fixes this by signing the exchange with a certificate-backed key." },
  { q: "Why is elliptic-curve cryptography attractive compared with RSA?",
    options: ["It needs no keys, because the curve itself is kept secret", "It gives equivalent security with much smaller keys", "It is a symmetric cipher, so it is much faster than RSA", "It is unbreakable by quantum computers, unlike RSA"],
    answer: 1, explain: "A 256-bit ECC key offers security roughly comparable to 3072-bit RSA, so it's faster and lighter. Like RSA, it's vulnerable to large quantum computers." },
  { q: "'Textbook' RSA (no padding) is unsafe mainly because it is:",
    options: ["Too slow to use with real key sizes", "Deterministic and malleable", "Symmetric, so both sides share d", "Limited to 8-bit messages"],
    answer: 1, explain: "The same message always gives the same ciphertext, and ciphertexts can be manipulated. Real RSA uses OAEP (encryption) and PSS (signatures)." },
];
