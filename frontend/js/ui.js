
// =====================================
// IMPORTS
// =====================================

import {
    setAuthToken,
    clearAuthToken
} from "./auth.js";

import {
    apiRequest
} from "./api.js";

import {
    getNotes,
    getNoteById,
    createNote,
    updateNote,
    patchNote,
    deleteNote
} from "./notes.js";


// =====================================
// DOM HELPER FUNCTIONS
// =====================================

// Find an HTML element by its ID.
function getElement(id) {
    return document.getElementById(id);
}


// Display a message safely.
function showMessage(containerId, message) {

    const container = getElement(containerId);

    container.replaceChildren();

    const paragraph = document.createElement("p");

    paragraph.textContent = message;

    container.appendChild(paragraph);
}


// Display an individual note safely.
function renderNote(containerId, note) {

    const container = getElement(containerId);

    container.replaceChildren();

    const noteCard = document.createElement("div");

    const title = document.createElement("h3");
    title.textContent = note.title;

    const content = document.createElement("p");
    content.textContent = note.content;

    const id = document.createElement("p");
    id.textContent = `Note ID: ${note.id}`;

    const owner = document.createElement("p");
    owner.textContent = `Owner: ${note.owner}`;

    noteCard.appendChild(id);
    noteCard.appendChild(title);
    noteCard.appendChild(content);
    noteCard.appendChild(owner);

    container.appendChild(noteCard);
}


// Display multiple notes.
function renderNotes(containerId, notes) {

    const container = getElement(containerId);

    container.replaceChildren();

    if (!Array.isArray(notes)) {
        showMessage(
            containerId,
            "Unexpected response format from server."
        );
        return;
    }

    if (notes.length === 0) {
        showMessage(containerId, "No notes found.");
        return;
    }

    notes.forEach(note => {

        const noteCard = document.createElement("div");

        noteCard.classList.add("note-card");

        const id = document.createElement("p");
        id.textContent = `Note ID: ${note.id}`;

        const title = document.createElement("h3");
        title.textContent = note.title;

        const content = document.createElement("p");
        content.textContent = note.content;

        const owner = document.createElement("p");
        owner.textContent = `Owner: ${note.owner}`;

        noteCard.appendChild(id);
        noteCard.appendChild(title);
        noteCard.appendChild(content);
        noteCard.appendChild(owner);

        container.appendChild(noteCard);
    });
}


// Display API errors.
function showError(containerId, error) {

    console.error(error);

    showMessage(containerId, error.message);
}


// =====================================
// AUTHENTICATION FORM
// =====================================

const authForm = getElement("get-auth-jwt");

authForm.addEventListener("submit", async (event) => {

    event.preventDefault();

    const token = getElement("jwt-token").value.trim();

    if (!token) {
        showMessage("auth-status", "Please enter a JWT token.");
        return;
    }

    // Temporarily set the token.
    setAuthToken(token);

    try {

        // Verify token through a protected endpoint.
        await apiRequest("/notes/?limit=1&skip=0");

        showMessage(
            "auth-status",
            "Authentication successful."
        );

    } catch (error) {

        // Remove invalid token.
        clearAuthToken();

        showError("auth-status", error);
    }
});


// =====================================
// GET ALL NOTES FORM
// =====================================

const getNotesForm = getElement("get-notes-form");

getNotesForm.addEventListener("submit", async (event) => {

    event.preventDefault();

    try {

        const limit = Number(getElement("notes-limit").value);

        const skip = Number(getElement("notes-skip").value);

        const notes = await getNotes(limit, skip);

        renderNotes("notes-container", notes);

    } catch (error) {

        showError("notes-container", error);
    }
});


// =====================================
// GET NOTE BY ID FORM
// =====================================

const getNoteByIdForm = getElement("get-note-by-id-form");

getNoteByIdForm.addEventListener("submit", async (event) => {

    event.preventDefault();

    const noteId = getElement("get-note-id").value;

    try {

        const note = await getNoteById(noteId);

        renderNote("single-note-container", note);

    } catch (error) {

        showError("single-note-container", error);
    }
});


// =====================================
// CREATE NOTE FORM - POST
// =====================================

const createNoteForm = getElement("create-note-form");

createNoteForm.addEventListener("submit", async (event) => {

    event.preventDefault();

    const noteData = {
        title: getElement("create-title").value,
        content: getElement("create-content").value
    };

    try {

        const createdNote = await createNote(noteData);

        renderNote("create-note-result", createdNote);

        createNoteForm.reset();

    } catch (error) {

        showError("create-note-result", error);
    }
});


// =====================================
// UPDATE NOTE FORM - PUT
// =====================================

const updateNoteForm = getElement("update-note-form");

updateNoteForm.addEventListener("submit", async (event) => {

    event.preventDefault();

    const noteId = getElement("put-note-id").value;

    const noteData = {
        title: getElement("put-title").value,
        content: getElement("put-content").value
    };

    try {

        const updatedNote = await updateNote(noteId, noteData);

        renderNote("update-note-result", updatedNote);

        updateNoteForm.reset();

    } catch (error) {

        showError("update-note-result", error);
    }
});


// =====================================
// PARTIAL UPDATE FORM - PATCH
// =====================================

const patchNoteForm = getElement("patch-note-form");

patchNoteForm.addEventListener("submit", async (event) => {

    event.preventDefault();

    const noteId = getElement("patch-note-id").value;

    const noteData = {};

    const title = getElement("patch-title").value;

    const content = getElement("patch-content").value;


    // Include only fields that have values.
    if (title.trim() !== "") {
        noteData.title = title;
    }

    if (content.trim() !== "") {
        noteData.content = content;
    }


    // At least one field must be provided.
    if (Object.keys(noteData).length === 0) {

        showMessage(
            "patch-note-result",
            "Provide at least one field to update."
        );

        return;
    }


    try {

        const updatedNote = await patchNote(noteId, noteData);

        renderNote("patch-note-result", updatedNote);

        patchNoteForm.reset();

    } catch (error) {

        showError("patch-note-result", error);
    }
});


// =====================================
// DELETE NOTE FORM
// =====================================

const deleteNoteForm = getElement("delete-note-form");

deleteNoteForm.addEventListener("submit", async (event) => {

    event.preventDefault();

    const noteId = getElement("delete-note-id").value;

    const confirmed = window.confirm(
        `Are you sure you want to delete note ${noteId}?`
    );

    if (!confirmed) {
        return;
    }

    try {

        await deleteNote(noteId);

        showMessage(
            "delete-note-result",
            `Note ${noteId} deleted successfully.`
        );

        deleteNoteForm.reset();

    } catch (error) {

        showError("delete-note-result", error);
    }
});
