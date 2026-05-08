// Event listener for recommend button
document.getElementById('recommend-btn').addEventListener('click', async () => {
    const checkedBoxes = document.querySelectorAll('#movies input:checked');
    const likedTitles = Array.from(checkedBoxes).map(cb => cb.value);

    if (likedTitles.length === 0) {
        document.getElementById('recommendations').innerHTML = '<p>Please select at least one movie you like.</p>';
        return;
    }

    try {
        const response = await fetch('/recommend', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ liked: likedTitles }),
        });

        const data = await response.json();
        const recommendationsDiv = document.getElementById('recommendations');
        recommendationsDiv.innerHTML = '';

        data.recommendations.forEach(rec => {
            const recItem = document.createElement('div');
            recItem.className = 'recommendation-item';
            recItem.textContent = `${rec.title} (Similarity: ${rec.similarity}%)`;
            recommendationsDiv.appendChild(recItem);
        });
    } catch (error) {
        console.error('Error:', error);
        document.getElementById('recommendations').innerHTML = '<p>An error occurred. Please try again.</p>';
    }
});