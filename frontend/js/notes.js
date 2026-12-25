
// =====================================
// IMPORT API REQUEST FUNCTION
// =====================================

import { apiRequest } from "./api.js";


// =====================================
// GET ALL NOTES
// =====================================

export async function getNotes(limit = 10, skip = 0) {

    const params = new URLSearchParams({
        limit: limit,
        skip: skip
    });

    return await apiRequest(`/notes/?${params}`);
}


// =====================================
// GET NOTE BY ID
// =====================================

export async function getNoteById(noteId) {

    return await apiRequest(
        `/notes/${encodeURIComponent(noteId)}`
    );
}


// =====================================
// CREATE NOTE - POST
// =====================================

export async function createNote(noteData) {

    return await apiRequest("/notes/", {
        method: "POST",
        body: JSON.stringify(noteData)
    });
}


// =====================================
// UPDATE NOTE - PUT
// =====================================

export async function updateNote(noteId, noteData) {

    return await apiRequest(
        `/notes/${encodeURIComponent(noteId)}`,
        {
            method: "PUT",
            body: JSON.stringify(noteData)
        }
    );
}


// =====================================
// PARTIAL UPDATE NOTE - PATCH
// =====================================

export async function patchNote(noteId, noteData) {

    return await apiRequest(
        `/notes/${encodeURIComponent(noteId)}`,
        {
            method: "PATCH",
            body: JSON.stringify(noteData)
        }
    );
}


// =====================================
// DELETE NOTE
// =====================================

export async function deleteNote(noteId) {

    return await apiRequest(
        `/notes/${encodeURIComponent(noteId)}`,
        {
            method: "DELETE"
        }
    );
}
