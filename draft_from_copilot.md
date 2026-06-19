+-----------------------------+
| Customer                    |
+-----------------------------+
| - name: String              |
| - purchaseHistory: List<Transaction> |
+-----------------------------+
| +verifyIdentity(): bool     |
+-----------------------------+

             1
             |
             *
+-----------------------------+
| Transaction                 |
+-----------------------------+
| - items: List<FoodItem>     |
| - totalCost: double         |
| - date: Date                |
+-----------------------------+
| +calculateTotal(): double   |
+-----------------------------+

             *
             |
             *
+-----------------------------+
| FoodItem                    |
+-----------------------------+
| - name: String              |
| - price: double             |
| - category: String          |
| - popularity: int           |
+-----------------------------+

+-----------------------------+
| Menu                        |
+-----------------------------+
| - items: List<FoodItem>     |
+-----------------------------+
| +filterByCategory(category: String): List<FoodItem> |
| +addItem(item: FoodItem): void                      |
+-----------------------------+