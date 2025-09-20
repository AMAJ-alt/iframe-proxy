# Iframe Proxy

## Project Overview
This project was created with the goal of embedding a remote PHP-based UI (`index.php`) in an iframe on a local frontend, while attempting to bypass cross-origin restrictions and allow direct JavaScript interaction with the iframe content.

---

## What We Tried
1. **Reverse Proxy with FastAPI**  
   - A full proxy server was set up using FastAPI and httpx to serve all PHP, JS, CSS, and image files from the remote server through a local origin (`localhost:8000`).  
   - HTTP headers that typically block iframes (`X-Frame-Options`, `Content-Security-Policy`, etc.) were stripped.  
   - Content-Encoding issues (gzip/deflate) were handled to prevent loading errors in the browser.

2. **Cross-Origin JavaScript Access**  
   - Attempts were made to directly call functions (like `defineFlowChart`) inside the iframe from the parent page.  
   - This was blocked by the browser due to the **same-origin policy**, and could not be bypassed without modifying the remote server or using `postMessage` communication.

---

## Outcome
Despite successfully proxying all resources and fixing loading errors, **direct JS access to the iframe content failed** due to browser security restrictions.  
The only reliable method to interact with the iframe content would require the cooperation of the remote server to implement `window.postMessage` or other cross-origin communication.

---

## Usage (Partial Success)
1. Run the FastAPI proxy:
```bash
    fastapi dev ./api/main.py
