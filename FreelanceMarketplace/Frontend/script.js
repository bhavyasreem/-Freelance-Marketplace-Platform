const API_BASE = "http://127.0.0.1:8000";

// Auth Helpers
function getUser() {
    const userStr = localStorage.getItem("marketplace_user");
    return userStr ? JSON.parse(userStr) : null;
}

function setUser(user) {
    localStorage.setItem("marketplace_user", JSON.stringify(user));
}

function logout() {
    localStorage.removeItem("marketplace_user");
    window.location.href = "index.html";
}

// Fetch Helper
async function apiFetch(endpoint, options = {}) {
    const url = `${API_BASE}${endpoint}`;
    
    // Default headers
    const headers = {
        "Content-Type": "application/json",
        ...(options.headers || {})
    };
    
    const config = {
        ...options,
        headers
    };
    
    try {
        const response = await fetch(url, config);
        const data = await response.json();
        if (!response.ok) {
            throw new Error(data.error || `HTTP error! status: ${response.status}`);
        }
        return data;
    } catch (error) {
        console.error(`API Fetch Error (${endpoint}):`, error);
        throw error;
    }
}

// Dynamic Navbar Rendering
function initNavbar() {
    const navAuth = document.getElementById("nav-auth");
    if (!navAuth) return;
    
    const user = getUser();
    if (user) {
        // Logged In
        navAuth.innerHTML = `
            <span style="font-size: 14px; color: var(--text-secondary); margin-right: 15px;">
                Logged in as: <strong class="text-accent" style="font-weight: 600;">${user.name}</strong> (${user.role})
            </span>
            <a href="dashboard.html" class="btn btn-secondary" style="margin-right: 10px;">Dashboard</a>
            <button onclick="logout()" class="btn btn-primary">Logout</button>
        `;
        
        // Show all nav links when logged in
        const mainNav = document.getElementById("main-nav");
        if (mainNav) {
            mainNav.innerHTML = `
                <li><a href="index.html" id="nav-home">Home</a></li>
                <li><a href="projects.html" id="nav-projects">Projects</a></li>
                <li><a href="bids.html" id="nav-bids">Bids</a></li>
                <li><a href="contracts.html" id="nav-contracts">Contracts</a></li>
            `;
        }
    } else {
        // Logged Out
        navAuth.innerHTML = `
            <a href="login.html" class="btn btn-secondary">Login</a>
            <a href="register.html" class="btn btn-primary">Register</a>
        `;
        
        // Minimal nav links when logged out
        const mainNav = document.getElementById("main-nav");
        if (mainNav) {
            mainNav.innerHTML = `
                <li><a href="index.html" id="nav-home">Home</a></li>
                <li><a href="projects.html" id="nav-projects">Browse Projects</a></li>
            `;
        }
    }
    
    // Highlight Active Link
    const activePage = window.location.pathname.split("/").pop();
    const navLinksMap = {
        "index.html": "nav-home",
        "projects.html": "nav-projects",
        "bids.html": "nav-bids",
        "contracts.html": "nav-contracts",
        "dashboard.html": "nav-dashboard"
    };
    
    const activeId = navLinksMap[activePage] || "nav-home";
    const activeElem = document.getElementById(activeId);
    if (activeElem) {
        activeElem.classList.add("active");
    }
}

// Check auth state on pages requiring login
function checkAuthentication() {
    const user = getUser();
    const currentPage = window.location.pathname.split("/").pop();
    const publicPages = ["index.html", "login.html", "register.html", "projects.html"];
    
    // If not logged in and requesting private page, redirect to login
    if (!user && !publicPages.includes(currentPage) && currentPage !== "") {
        window.location.href = "login.html";
    }
}

// Standard Alert Message
function showToast(message, type = "success") {
    const toast = document.createElement("div");
    toast.style.position = "fixed";
    toast.style.bottom = "20px";
    toast.style.right = "20px";
    toast.style.padding = "14px 24px";
    toast.style.borderRadius = "8px";
    toast.style.color = "#fff";
    toast.style.zIndex = "10000";
    toast.style.fontWeight = "600";
    toast.style.fontSize = "14px";
    toast.style.boxShadow = "0 4px 12px rgba(0, 0, 0, 0.15)";
    toast.style.transition = "all 0.3s ease";
    
    if (type === "success") {
        toast.style.backgroundColor = "var(--success)";
    } else if (type === "error") {
        toast.style.backgroundColor = "var(--danger)";
    } else {
        toast.style.backgroundColor = "var(--warning)";
    }
    
    toast.innerText = message;
    document.body.appendChild(toast);
    
    setTimeout(() => {
        toast.style.opacity = "0";
        setTimeout(() => toast.remove(), 300);
    }, 3000);
}

// On Document Load
document.addEventListener("DOMContentLoaded", () => {
    checkAuthentication();
    initNavbar();
});
