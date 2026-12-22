from polytypo import transform

with open('plots-gallery/index.html', 'r') as f:
    file = f.read()
    better = transform(file, locale='en-US', mode='html')
    print(better)