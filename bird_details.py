BIRD_DETAILS = {

    "Cattle_Egret": {
        "name": "Cattle Egret",
        "scientific_name": "Bubulcus ibis",
        "description": "A white heron commonly found near grasslands, farms and cattle.",
        "habitat": "Grasslands, wetlands, farms and open areas",
        "food": "Insects, frogs, small fish and other small animals",
        "sound": "Cattle Egret produces short calls and croaking sounds."
    },

    "Common_Kingfisher": {
        "name": "Common Kingfisher",
        "scientific_name": "Alcedo atthis",
        "description": "A small colourful bird known for hunting fish near water.",
        "habitat": "Rivers, lakes, ponds and streams",
        "food": "Small fish, insects and aquatic animals",
        "sound": "Common Kingfisher produces a sharp high-pitched call."
    },

    "House_Crow": {
        "name": "House Crow",
        "scientific_name": "Corvus splendens",
        "description": "A highly adaptable crow commonly found around human settlements.",
        "habitat": "Cities, villages, towns and agricultural areas",
        "food": "Insects, grains, fruits, food waste and small animals",
        "sound": "House Crow produces a familiar harsh cawing sound."
    },

    "Indian_Peacock": {
        "name": "Indian Peacock",
        "scientific_name": "Pavo cristatus",
        "description": "The national bird of India, famous for its colourful tail feathers.",
        "habitat": "Forests, grasslands, agricultural areas and villages",
        "food": "Seeds, grains, insects, fruits and small reptiles",
        "sound": "Indian Peacock produces loud calls, especially during breeding season."
    },

    "Indian_Roller": {
        "name": "Indian Roller",
        "scientific_name": "Coracias benghalensis",
        "description": "A colourful Indian bird known for its blue wings and rolling flight display.",
        "habitat": "Open forests, farmland, grasslands and roadside areas",
        "food": "Insects, frogs, small reptiles and small animals",
        "sound": "Indian Roller produces a variety of harsh and chattering calls."
    }
}


def get_bird_details(bird_name):

    return BIRD_DETAILS.get(
        bird_name,
        {
            "name": bird_name,
            "scientific_name": "Information unavailable",
            "description": "Bird information is not available.",
            "habitat": "Unknown",
            "food": "Unknown",
            "sound": "Sound information unavailable."
        }
    )