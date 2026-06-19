+-------------------------------+
| Customer                      |
+-------------------------------+
| - name: String                |
| - purchaseHistory: List<Transaction> |
+-------------------------------+
| +verifyIdentity(): bool       |
| +addPurchase(tx: Transaction): void |
+-------------------------------+

          1
          |
          |
          *
+-------------------------------+
| Transaction                   |
+-------------------------------+
| - items: List<FoodItem>       |
| - date: Date                  |
+-------------------------------+
| +calculateTotal(): float      |
| +addItem(item: FoodItem): void|
| +removeItem(item: FoodItem): void |
+-------------------------------+

          *
          |
          |
          *
+-------------------------------+
| FoodItem                      |
+-------------------------------+
| - name: String                |
| - price: float                |
| - category: String            |
| - popularity: int             |
+-------------------------------+
| +updatePopularity(): void     |
+-------------------------------+

+-------------------------------+
| Menu                          |
+-------------------------------+
| - items: List<FoodItem>       |
+-------------------------------+
| +addItem(item: FoodItem): void|
| +removeItem(item: FoodItem): void |
| +filterByCategory(category: String): List<FoodItem> |
+-------------------------------+