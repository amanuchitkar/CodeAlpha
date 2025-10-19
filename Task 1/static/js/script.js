// Get DOM elements
const urlForm = document.getElementById('urlForm');
const urlInput = document.getElementById('urlInput');
const shortenBtn = document.getElementById('shortenBtn');
const resultDiv = document.getElementById('result');
const errorDiv = document.getElementById('error');
const errorMessage = document.getElementById('errorMessage');
const originalUrl = document.getElementById('originalUrl');
const shortUrl = document.getElementById('shortUrl');
const shortCode = document.getElementById('shortCode');
const copyBtn = document.getElementById('copyBtn');
const urlList = document.getElementById('urlList');

// Form submit handler
urlForm.addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const url = urlInput.value.trim();
    
    if (!url) {
        showError('Please enter a URL');
        return;
    }
    
    // Disable button during request
    shortenBtn.disabled = true;
    shortenBtn.textContent = 'Shortening...';
    hideMessages();
    
    try {
        const response = await fetch('/api/shorten', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ url: url })
        });
        
        const data = await response.json();
        
        if (response.ok) {
            showResult(data);
            urlInput.value = '';
            loadRecentUrls(); // Refresh the list
        } else {
            showError(data.error || 'Failed to shorten URL');
        }
    } catch (error) {
        showError('Network error. Please try again.');
        console.error('Error:', error);
    } finally {
        shortenBtn.disabled = false;
        shortenBtn.textContent = 'Shorten';
    }
});

// Show result
function showResult(data) {
    originalUrl.href = data.original_url;
    originalUrl.textContent = data.original_url;
    shortUrl.href = data.short_url;
    shortUrl.textContent = data.short_url;
    shortCode.textContent = data.short_code;
    
    resultDiv.classList.remove('hidden');
    errorDiv.classList.add('hidden');
}

// Show error
function showError(message) {
    errorMessage.textContent = message;
    errorDiv.classList.remove('hidden');
    resultDiv.classList.add('hidden');
}

// Hide messages
function hideMessages() {
    resultDiv.classList.add('hidden');
    errorDiv.classList.add('hidden');
}

// Copy to clipboard
copyBtn.addEventListener('click', async () => {
    const url = shortUrl.textContent;
    
    try {
        await navigator.clipboard.writeText(url);
        const originalText = copyBtn.textContent;
        copyBtn.textContent = '✅ Copied!';
        copyBtn.classList.add('copied');
        
        setTimeout(() => {
            copyBtn.textContent = originalText;
            copyBtn.classList.remove('copied');
        }, 2000);
    } catch (error) {
        console.error('Failed to copy:', error);
        // Fallback for older browsers
        const textArea = document.createElement('textarea');
        textArea.value = url;
        document.body.appendChild(textArea);
        textArea.select();
        try {
            document.execCommand('copy');
            copyBtn.textContent = '✅ Copied!';
        } catch (err) {
            console.error('Fallback copy failed:', err);
        }
        document.body.removeChild(textArea);
    }
});

// Load recent URLs
async function loadRecentUrls() {
    try {
        const response = await fetch('/api/urls');
        const urls = await response.json();
        
        if (urls.length === 0) {
            urlList.innerHTML = '<p class="loading">No URLs shortened yet. Be the first!</p>';
            return;
        }
        
        urlList.innerHTML = urls.map(url => `
            <div class="url-item">
                <div class="url-item-header">
                    <span class="url-item-code">/${url.short_code}</span>
                    <span class="url-item-clicks">👆 ${url.clicks} clicks</span>
                </div>
                <div class="url-item-url">${url.original_url}</div>
            </div>
        `).join('');
    } catch (error) {
        console.error('Error loading URLs:', error);
        urlList.innerHTML = '<p class="loading">Failed to load recent URLs</p>';
    }
}

// Load recent URLs on page load
document.addEventListener('DOMContentLoaded', () => {
    loadRecentUrls();
    
    // Refresh recent URLs every 30 seconds
    setInterval(loadRecentUrls, 30000);
});
