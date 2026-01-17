const BASE_URL = "http://localhost:8000/carts";

export const getCarts = async () => {
  const res = await fetch(BASE_URL);
  return res.json();
};

export const createCart = async (cart) => {
  const res = await fetch(BASE_URL, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(cart),
  });
  return res.json();
};

export const updateCart = async (id, cart) => {
  const res = await fetch(`${BASE_URL}/${id}`, {
    method: "PUT",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(cart),
  });
  return res.json();
};

export const deleteCart = async (id) => {
  await fetch(`${BASE_URL}/${id}`, {
    method: "DELETE",
  });
};
