# recommendations/crop_details.py

crops = [
    # Vegetables
    {
        'name': 'Beetroot',
        'type': 'Vegetable',
        'image': 'crops/vegetables/beeroot.jpeg',
        'description': 'Beetroot is a root vegetable rich in vitamins and minerals.',
        'soil': 'Well-drained, loamy soil',
        'season': 'Cool season',
        'tips': ['Water regularly', 'Use compost for better growth'],
        'fertilizers': [
            {'name': 'Urea', 'dosage': '30 kg/acre'},
            {'name': 'Single Super Phosphate', 'dosage': '20 kg/acre'},
            {'name': 'Potash', 'dosage': '15 kg/acre'}
        ]
    },
    {
        'name': 'Cauliflower',
        'type': 'Vegetable',
        'image': 'crops/vegetables/califlower.jpeg',
        'description': 'Cauliflower grows best in cool temperatures and fertile soil.',
        'soil': 'Loamy, fertile soil',
        'season': 'Winter',
        'tips': ['Protect from pests', 'Fertilize with nitrogen'],
        'fertilizers': [
            {'name': 'Urea', 'dosage': '40 kg/acre'},
            {'name': 'Single Super Phosphate', 'dosage': '25 kg/acre'},
            {'name': 'Potash', 'dosage': '20 kg/acre'}
        ]
    },
    {
        'name': 'Carrot',
        'type': 'Vegetable',
        'image': 'crops/vegetables/carrot.jpeg',
        'description': 'Carrots are root vegetables that prefer loose soil for straight growth.',
        'soil': 'Sandy loam',
        'season': 'Cool season',
        'tips': ['Keep soil moist', 'Thin seedlings for proper growth'],
        'fertilizers': [
            {'name': 'Compost', 'dosage': '25 kg/acre'},
            {'name': 'Potash', 'dosage': '15 kg/acre'}
        ]
    },
    {
        'name': 'Ladies Finger',
        'type': 'Vegetable',
        'image': 'crops/vegetables/ladiesfinger.jpeg',
        'description': 'Also known as Okra, it grows well in warm climates.',
        'soil': 'Well-drained, fertile soil',
        'season': 'Summer',
        'tips': ['Water moderately', 'Support stems if tall'],
        'fertilizers': [
            {'name': 'Urea', 'dosage': '30 kg/acre'},
            {'name': 'Potash', 'dosage': '20 kg/acre'}
        ]
    },
    {
        'name': 'Onion',
        'type': 'Vegetable',
        'image': 'crops/vegetables/onion.jpeg',
        'description': 'Onions grow best in cool climates with plenty of sunlight.',
        'soil': 'Loamy, well-drained soil',
        'season': 'Winter',
        'tips': ['Keep soil loose', 'Use nitrogen fertilizer for leaf growth'],
        'fertilizers': [
            {'name': 'Urea', 'dosage': '35 kg/acre'},
            {'name': 'Single Super Phosphate', 'dosage': '25 kg/acre'},
            {'name': 'Potash', 'dosage': '15 kg/acre'}
        ]
    },

    # Fruits
    {
        'name': 'Apple',
        'type': 'Fruit',
        'image': 'crops/fruits/apple.jpeg',
        'description': 'Apples grow well in temperate climates with well-drained soil.',
        'soil': 'Loamy, slightly acidic',
        'season': 'Autumn',
        'tips': ['Prune regularly', 'Protect from frost'],
        'fertilizers': [
            {'name': 'Nitrogen', 'dosage': '50 g/tree'},
            {'name': 'Potash', 'dosage': '30 g/tree'},
            {'name': 'Phosphorus', 'dosage': '25 g/tree'}
        ]
    },
    {
        'name': 'Banana',
        'type': 'Fruit',
        'image': 'crops/fruits/banana.jpeg',
        'description': 'Bananas need tropical climate and plenty of water.',
        'soil': 'Fertile, well-drained soil',
        'season': 'Year-round',
        'tips': ['Water frequently', 'Use organic fertilizer'],
        'fertilizers': [
            {'name': 'Compost', 'dosage': '2 kg/plant'},
            {'name': 'Urea', 'dosage': '50 g/plant'},
            {'name': 'Muriate of Potash', 'dosage': '40 g/plant'}
        ]
    },
    {
        'name': 'Grapes',
        'type': 'Fruit',
        'image': 'crops/fruits/grapes.jpeg',
        'description': 'Grapes grow best in sunny areas with good drainage.',
        'soil': 'Sandy loam',
        'season': 'Summer',
        'tips': ['Prune vines', 'Ensure trellis support'],
        'fertilizers': [
            {'name': 'Urea', 'dosage': '40 g/vine'},
            {'name': 'Single Super Phosphate', 'dosage': '30 g/vine'},
            {'name': 'Potash', 'dosage': '20 g/vine'}
        ]
    },
    {
        'name': 'Leech',
        'type': 'Fruit',
        'image': 'crops/fruits/leech.jpeg',
        'description': 'Leech (or Lychee) grows in tropical/subtropical climates.',
        'soil': 'Loamy, well-drained',
        'season': 'Summer',
        'tips': ['Protect from frost', 'Water regularly'],
        'fertilizers': [
            {'name': 'Urea', 'dosage': '30 g/tree'},
            {'name': 'Potash', 'dosage': '20 g/tree'},
            {'name': 'Phosphorus', 'dosage': '25 g/tree'}
        ]
    },
    {
        'name': 'Mango',
        'type': 'Fruit',
        'image': 'crops/fruits/mango.jpeg',
        'description': 'Mangoes thrive in tropical climates and need full sun.',
        'soil': 'Sandy or loamy soil',
        'season': 'Summer',
        'tips': ['Prune regularly', 'Protect from strong winds'],
        'fertilizers': [
            {'name': 'Urea', 'dosage': '50 g/tree'},
            {'name': 'Single Super Phosphate', 'dosage': '25 g/tree'},
            {'name': 'Potash', 'dosage': '20 g/tree'}
        ]
    },

    # Flowers
    {
        'name': 'Hibiscus',
        'type': 'Flower',
        'image': 'crops/flowers/hibiscus.jpeg',
        'description': 'Hibiscus grows in warm climates and blooms brightly.',
        'soil': 'Well-drained, fertile soil',
        'season': 'Spring-Summer',
        'tips': ['Water regularly', 'Provide full sun'],
        'fertilizers': [
            {'name': 'Compost', 'dosage': '2 kg/plant'},
            {'name': 'Urea', 'dosage': '30 g/plant'}
        ]
    },
    {
        'name': 'Jasmine',
        'type': 'Flower',
        'image': 'crops/flowers/jasmine.jpeg',
        'description': 'Jasmine is fragrant and grows best in tropical regions.',
        'soil': 'Loamy, fertile',
        'season': 'Summer',
        'tips': ['Prune after flowering', 'Ensure good sunlight'],
        'fertilizers': [
            {'name': 'Compost', 'dosage': '1.5 kg/plant'},
            {'name': 'Potash', 'dosage': '20 g/plant'}
        ]
    },
    {
        'name': 'Rose',
        'type': 'Flower',
        'image': 'crops/flowers/rose.jpeg',
        'description': 'Roses need well-drained soil and sunlight for healthy blooms.',
        'soil': 'Loamy, slightly acidic',
        'season': 'Spring-Summer',
        'tips': ['Prune dead stems', 'Use rose fertilizer'],
        'fertilizers': [
            {'name': 'Compost', 'dosage': '2 kg/plant'},
            {'name': 'Urea', 'dosage': '20 g/plant'},
            {'name': 'Potash', 'dosage': '15 g/plant'}
        ]
    },
    {
        'name': 'Sunflower',
        'type': 'Flower',
        'image': 'crops/flowers/sunflower.jpeg',
        'description': 'Sunflowers require full sun and open soil.',
        'soil': 'Loamy, well-drained',
        'season': 'Summer',
        'tips': ['Water moderately', 'Support tall stems'],
        'fertilizers': [
            {'name': 'Urea', 'dosage': '25 g/plant'},
            {'name': 'Single Super Phosphate', 'dosage': '15 g/plant'}
        ]
    },
    {
        'name': 'Tulips',
        'type': 'Flower',
        'image': 'crops/flowers/tulips.jpeg',
        'description': 'Tulips grow best in temperate climates with proper chilling.',
        'soil': 'Sandy, well-drained',
        'season': 'Spring',
        'tips': ['Plant bulbs in autumn', 'Avoid waterlogging'],
        'fertilizers': [
            {'name': 'Compost', 'dosage': '1 kg/plant'},
            {'name': 'Potash', 'dosage': '10 g/plant'}
        ]
    },
]




