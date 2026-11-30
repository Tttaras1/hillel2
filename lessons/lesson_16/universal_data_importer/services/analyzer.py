from collections import defaultdict


class DataAnalyzer:
    def calculate_total_value(self, products):
        return sum(product.price for product in products)

    def calculate_average_price(self, products):
        if not products:
            raise ValueError("Cannot calculate the average price of an empty product list.")

        return self.calculate_total_value(products) / len(products)

    def get_most_expensive(self, products):
        if not products:
            raise ValueError("Cannot get the most expensive product from an empty list.")

        return max(products, key=lambda product: product.price)

    def group_by_category(self, products):
        grouped = defaultdict(list)

        for product in products:
            grouped[product.category].append(product)

        return dict(grouped)
