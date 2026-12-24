# Bug Reports

Practice target: https://with-bugs.practicesoftwaretesting.com

## Template: copy for each bug

**Title:**
**Environment:** browser, OS, URL
**Severity:** Critical / High / Medium / Low
**Steps to reproduce:**
1.

**Expected result:**
**Actual result:**
**Evidence:** screenshot or API response

---

## BUG-01: Rejected order shows "Payment was successful" and no error

**Environment:** Chrome 159, Windows 11, https://practicesoftwaretesting.com, 2026-12-24
**Severity:** High. The buyer believes the order went through, but it does not exist.
**Steps to reproduce:**
1. Add a product to the cart and check out as a guest.
2. Choose Netherlands, postal code `1012AB`, house number `1`, and wait for the auto-fill.
3. Change the city to `Test City` and continue.
4. Choose Cash on Delivery, press "Check payment", then "Confirm".

**Expected result:** An error says that the address was rejected.
**Actual result:** "Payment was successful" stays on screen, with no error and no
invoice number. The product stays in the cart.
**Evidence:** `POST /invoices/guest` returns 422: "The billing_country does not match
the entered address. The city does not belong to the selected country."
**Note:** The same happens with the real city `Amsterdam` for this postal code.
