function addToCart(name, price, image){

    let cart = JSON.parse(localStorage.getItem("cart")) || [];

    let product = {
        name: name,
        price: price,
        image: image
    };

    cart.push(product);

    localStorage.setItem("cart", JSON.stringify(cart));

    let notification = document.getElementById("notification");

    if(notification){

        notification.style.display = "block";

        setTimeout(function(){

            notification.style.display = "none";

        }, 2000);
    }

    let audio = new Audio(
        "https://assets.mixkit.co/active_storage/sfx/270/270-preview.mp3"
    );

    audio.play();
}

function renderCart(){

    let cart = JSON.parse(localStorage.getItem("cart")) || [];

    let cartItems = document.getElementById("cartItems");

    let totalPrice = document.getElementById("totalPrice");

    if(!cartItems){
        return;
    }

    cartItems.innerHTML = "";

    let total = 0;

    cart.forEach(function(item){

        let priceNumber = parseInt(
            item.price.replace("$","")
        );

        total += priceNumber;

        let card = document.createElement("div");

        card.className = "cart-item";

        card.innerHTML = `

        <img src="${item.image}">

        <div class="cart-content">

            <div class="cart-title">
                ${item.name}
            </div>

            <div class="cart-price">
                ${item.price}
            </div>

        </div>

        `;

        cartItems.appendChild(card);

    });

    if(totalPrice){

        totalPrice.innerText = "$" + total;

    }
}

window.onload = function(){

    renderCart();

}