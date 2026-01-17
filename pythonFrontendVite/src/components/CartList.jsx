import { useEffect, useState } from "react";
import {
  getCarts,
  createCart,
  updateCart,
  deleteCart,
} from "../api";

export default function CartList() {
  const [carts, setCarts] = useState([]);

  useEffect(() => {
    loadCarts();
  }, []);

  const loadCarts = async () => {
    const data = await getCarts();
    setCarts(data);
  };

  const addCart = async () => {
    await createCart({
      product_name: "iPhone",
      price: 80000,
      quantity: 1,
    });
    loadCarts();
  };

  const increaseQty = async (cart) => {
    await updateCart(cart.id, {
      ...cart,
      quantity: cart.quantity + 1,
    });
    loadCarts();
  };

  const decreaseQty = async (cart) => {
    if (cart.quantity === 1) return;
    await updateCart(cart.id, {
      ...cart,
      quantity: cart.quantity - 1,
    });
    loadCarts();
  };

  const removeCart = async (id) => {
    await deleteCart(id);
    loadCarts();
  };

  return (
    <div>
      <h2>Cart Items</h2>

      <button onClick={addCart}>Add to Cart</button>

      <ul>
        {carts.map((cart) => (
          <li key={cart.id}>
            <b>{cart.product_name}</b> ₹{cart.price}  
            Qty: {cart.quantity}

            <button onClick={() => increaseQty(cart)}>+</button>
            <button onClick={() => decreaseQty(cart)}>-</button>
            <button onClick={() => removeCart(cart.id)}>Delete</button>
          </li>
        ))}
      </ul>
    </div>
  );
}
