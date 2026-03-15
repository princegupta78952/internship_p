async function submitReview() {
    const name = document.getElementById('name').value;
    const rating = document.getElementById('rating').value;
    const review = document.getElementById('review-text').value;

    if(!name || !review) return alert("Please fill all fields");

    const response = await fetch('/add_review', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({name, rating, review})
    });

    if(response.ok) {
        document.getElementById('name').value = '';
        document.getElementById('review-text').value = '';
        loadReviews(); // Reviews list update karo
    }
}

async function loadReviews() {
    const response = await fetch('/get_reviews');
    const reviews = await response.json();
    const list = document.getElementById('reviews-list');
    list.innerHTML = '<h3>Customer Reviews</h3>';
    
    reviews.forEach(r => {
        list.innerHTML += `<div class="review-card">
            <strong>${r.name} (${r.rating}⭐)</strong>
            <p>${r.text}</p>
        </div>`;
    });
}

async function fetchSummary() {
    document.getElementById('summary-text').innerText = "Analyzing reviews...";
    const response = await fetch('/ai_summary');
    const data = await response.json();
    document.getElementById('summary-text').innerText = data.summary;
}

// Page load hone par reviews dikhao
loadReviews();