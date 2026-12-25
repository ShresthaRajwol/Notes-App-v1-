
// =====================================
// JWT AUTHENTICATION MANAGEMENT
// =====================================

// Token exists only in JavaScript memory.
let accessToken = null;


// Store JWT token.
export function setAuthToken(token) {
    accessToken = token;
}


// Retrieve JWT token.
export function getAuthToken() {
    return accessToken;
}


// Clear JWT token.
export function clearAuthToken() {
    accessToken = null;
}
