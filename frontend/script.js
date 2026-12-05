const form = document.getElementById("productForm");

form.addEventListener("submit", async (e) => {
    e.preventDefault();

    const id = document.getElementById("id").value;
    const category = document.getElementById("category").value;
    const name = document.getElementById("name").value;
    const price = document.getElementById("price").value;
    const quantity = document.getElementById("quantity").value;

    const product = {
        id,
        category,
        name,
        price,
        quantity,
    };

    const response = await fetch("http://127.0.0.1:8000/products", {
        method: "POST",
        headers: {
            "Content-Type": "application/json",
        },
        body: JSON.stringify(product),
    });

    const data = await response.json();

    console.log(data);

    if (response.ok) {
        alert("Product added successfully!");
    } else {
        alert("Failed to add product.");
    }
});