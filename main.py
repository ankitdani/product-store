import json

def load_data_from_file ():
    with open("products.json", 'r') as file:
        products = json.load(file)
    return products

def main():
    print("Hello from product-store!")
    products_data = load_data_from_file()
    # print(products_data)

    # electronic products with rating > 4
    filtered_data = [product for product in products_data if product["rating"] > 4 and product["category"] == "Electronics"]
    filtered_data_names = [data["product_name"] for data in filtered_data]
    # print(filtered_data_names)

    sorted_data_by_price = sorted(filtered_data, key = lambda x : x["price"], reverse=True)
    # print(sorted_data_by_price)

    sorted_data_by_rating = sorted(filtered_data, key = lambda x : x["rating"], reverse=True)
    # print(sorted_data_by_rating[0]["product_name"])

    req_data = [(prod["product_name"], prod["price"], prod["rating"]) for prod in sorted_data_by_rating]
    print(req_data)

    avg_price = round(sum(prod["price"] for prod in filtered_data) / len(filtered_data), 2)
    # print(avg_price)





if __name__ == "__main__":
    main()
