
// =====================================
// IMPORTS
// =====================================

import { API_BASE_URL } from "./config.js";

import { getAuthToken } from "./auth.js";


// =====================================
// CENTRAL API REQUEST FUNCTION
// =====================================

export async function apiRequest(path, options = {}) {

    // Default request headers.
    const headers = {
        "Accept": "application/json"
    };


    // Get JWT token.
    const token = getAuthToken();


    // Attach JWT if available.
    if (token) {
        headers["Authorization"] = `Bearer ${token}`;
    }


    // Add JSON content type when sending a body.
    if (options.body !== undefined) {
        headers["Content-Type"] = "application/json";
    }


    // Send request to FastAPI.
    const response = await fetch(
        `${API_BASE_URL}${path}`,
        {
            ...options,
            headers: {
                ...headers,
                ...options.headers
            }
        }
    );


    // Handle empty response (e.g. HTTP 204).
    if (response.status === 204) {
        if (!response.ok) {
            throw new Error("Request failed.");
        }

        return null;
    }


    // Read response body.
    const responseText = await response.text();


    // Convert JSON response into JavaScript data.
    let data = null;

    if (responseText) {
        try {
            data = JSON.parse(responseText);
        } catch {
            data = responseText;
        }
    }


    // Handle HTTP errors.
    if (!response.ok) {

        let errorMessage = "Something went wrong.";

        if (data && typeof data === "object") {
            errorMessage = data.detail
                ? (
                    typeof data.detail === "string"
                        ? data.detail
                        : JSON.stringify(data.detail)
                )
                : JSON.stringify(data);
        } else if (data) {
            errorMessage = data;
        }

        throw new Error(
            `HTTP ${response.status}: ${errorMessage}`
        );
    }


    // Return successful response data.
    return data;
}
