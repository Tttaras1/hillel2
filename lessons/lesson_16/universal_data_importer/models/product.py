class Product:
    def __init__(
        self,
        product_id,
        name,
        price,
        category
    ):
        self.product_id = product_id
        self.name = name
        self.price = price
        self.category = category

    def to_dict(self):
        return {
            "product_id": self.product_id,
            "name": self.name,
            "price": self.price,
            "category": self.category,
        }
