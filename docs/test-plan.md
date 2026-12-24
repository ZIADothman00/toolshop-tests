# Test Plan: Toolshop

## Scope
- API: products, search, filters, login, protected endpoints, cart
- UI: search, filters, login, cart, guest checkout

## Out of scope
- Performance and security testing

## Test cases

| ID | Type | Case | Expected | Priority | Status |
|---|---|---|---|---|---|
| API-01 | API | List products, page 1 | 200, every product has id, name, price > 0 | High | Automated |
| API-02 | API | Get a product that does not exist | 404 with an error message | Medium | Automated |
| API-03 | API | Login with unknown user or empty fields | 401, no token returned | High | Automated |
| API-04 | API | Get a product by id | 200, the requested product | High | Automated |
| API-05 | API | Search with no matches | 200, empty list | Medium | Automated |
| API-06 | API | Read profile with no token or an invalid one | 401 | High | Automated |
| API-07 | API | Login with a valid account | Token works on the profile | High | Automated, needs credentials |
| API-08 | API | Create a cart | 201, cart is empty | High | Automated |
| API-09 | API | Add a product, change its quantity | Cart holds the right quantity | High | Automated |
| API-10 | API | Add quantity 0 or -1 | 422, cart stays empty | High | Automated |
| API-11 | API | Remove a product, delete a cart | Cart is empty; deleted cart gives 404 | Medium | Automated |
| API-12 | API | Filter by category or price range | Only products that match | Medium | Automated |
| UI-01 | UI | Search for "hammer" | Only products with "hammer" in the name | High | Automated |
| UI-02 | UI | Search with no matches | "There are no products found." | Medium | Automated |
| UI-03 | UI | Login with an unknown user | Error message, stays on login page | High | Automated |
| UI-04 | UI | Submit an empty login form | Both fields reported as required | Medium | Automated |
| UI-05 | UI | Login with a valid account | Account page opens | High | Automated, needs credentials |
| UI-06 | UI | Add a product to the cart | Right name, quantity and total | High | Automated |
| UI-07 | UI | Change quantity to 3 | Total is price x 3 | High | Automated |
| UI-08 | UI | Remove the only product | "The cart is empty" | Medium | Automated |
| UI-09 | UI | Filter by category, then clear it | Only that category, then the full list | Medium | Automated |
| UI-10 | UI | Guest checkout, cash on delivery | Order confirmed with an invoice number, cart is gone | High | Automated |
| UI-11 | UI | Checkout with an address the shop rejects | Clear error message | High | To do, see BUG-01 |
