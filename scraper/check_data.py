import json
data = json.loads(open('data/products.json','r',encoding='utf-8').read())
print(f'Products: {len(data["products"])}')
print(f'Categories: {len(data["categories"])}')
for p in data['products'][:5]:
    print(f'  {p["id"]} | {p["category"]} | {p["title"][:50]}')
for c in data['categories']:
    print(f'  Cat: {c["slug"]}')
