# ----------------------------------
# AGRICARE DISEASE KNOWLEDGE BASE
# ----------------------------------

PESTICIDE_NOTE = (
    "Do not apply pesticides based only on an AI prediction. "
    "First confirm the crop and likely disease with a qualified "
    "agricultural expert. If chemical control is needed, use only "
    "a currently registered product whose label permits that crop "
    "and target disease. Follow the label dose, protective equipment "
    "requirements and pre-harvest interval."
)


def make_info(
    cause,
    symptoms,
    conditions,
    prevention,
    management,
    sources=None
):
    return {
        "cause": cause,
        "symptoms": symptoms,
        "favorable_conditions": conditions,
        "prevention": prevention,
        "management": management,
        "pesticide_note": PESTICIDE_NOTE,
        "sources": sources or []
    }


# ----------------------------------
# HEALTHY CLASS
# ----------------------------------

HEALTHY_INFO = make_info(
    cause="The model assigned the image to a healthy-leaf category.",
    symptoms=[
        "No disease-specific symptoms were identified by this model.",
        "Continue routine inspection of leaves, stems and growing conditions."
    ],
    conditions="Healthy growth still depends on suitable soil, water, nutrients and weather.",
    prevention=[
        "Use healthy planting material.",
        "Maintain appropriate plant spacing.",
        "Monitor plants regularly.",
        "Keep the field and tools clean."
    ],
    management=[
        "Continue normal crop care.",
        "Recheck plants if yellowing, spots, wilting or unusual growth appears."
    ]
)


# ----------------------------------
# DISEASE-SPECIFIC RULES
# ----------------------------------

RULES = [

    # TOMATO AND POTATO EARLY BLIGHT

    (
        "early_blight",
        make_info(
            cause="Fungal disease associated with Alternaria species, particularly Alternaria solani.",
            symptoms=[
                "Brown or dark spots, often beginning on older lower leaves.",
                "Larger spots may develop concentric, target-like rings.",
                "Yellowing and premature leaf drop may occur."
            ],
            conditions="Disease development is favoured by leaf wetness, rainfall, heavy dew and infected crop debris.",
            prevention=[
                "Remove infected leaves and crop debris.",
                "Maintain plant spacing and good airflow.",
                "Water near the soil rather than wetting foliage.",
                "Use mulch to reduce soil splashing.",
                "Rotate away from tomato, potato and related host crops where practical."
            ],
            management=[
                "Inspect lower leaves regularly.",
                "Remove affected plant material carefully.",
                "Improve airflow and irrigation practices.",
                "Seek local expert guidance if the disease continues spreading."
            ],
            sources=[
                {
                    "label": "University of Maryland Extension",
                    "url": "https://extension.umd.edu/resource/early-blight-tomatoes"
                },
                {
                    "label": "TNAU Agritech Portal",
                    "url": "https://agritech.tnau.ac.in/crop_protection/tomato_diseases_2.html"
                }
            ]
        )
    ),

    # TOMATO AND POTATO LATE BLIGHT

    (
        "late_blight",
        make_info(
            cause="Late blight is associated with the oomycete Phytophthora infestans.",
            symptoms=[
                "Water-soaked or dark irregular leaf lesions.",
                "Lesions can expand quickly in favourable weather.",
                "White growth may appear on the underside of affected leaves.",
                "Stems and fruits can also be affected."
            ],
            conditions="Cool, humid and persistently wet conditions can favour rapid disease spread.",
            prevention=[
                "Use healthy planting material.",
                "Avoid overhead irrigation where practical.",
                "Maintain good airflow.",
                "Remove volunteer potato plants and infected crop debris.",
                "Monitor neighbouring plants during favourable weather."
            ],
            management=[
                "Isolate severely affected plant material where practical.",
                "Avoid moving infected leaves between fields.",
                "Contact a local agricultural specialist promptly because late blight can spread rapidly.",
                "Follow locally recommended disease-management practices."
            ]
        )
    ),

    # BACTERIAL SPOT

    (
        "bacterial_spot",
        make_info(
            cause="Bacterial spot is associated with Xanthomonas species. The responsible species can vary by crop.",
            symptoms=[
                "Small dark or water-soaked spots on leaves.",
                "Lesions may have yellow margins.",
                "Severe infections can cause leaf damage and defoliation.",
                "Fruit symptoms can occur in susceptible crops."
            ],
            conditions="Warm, wet weather, splashing water and prolonged leaf wetness can favour spread.",
            prevention=[
                "Use disease-free seed and healthy transplants.",
                "Avoid working with wet plants.",
                "Avoid overhead irrigation where possible.",
                "Clean tools between affected and healthy plants.",
                "Rotate crops and remove infected debris."
            ],
            management=[
                "Remove severely affected plant material.",
                "Avoid moving contaminated soil and water between plots.",
                "Request confirmation from an agricultural specialist before selecting a treatment."
            ]
        )
    ),

    # POWDERY MILDEW

    (
        "powdery_mildew",
        make_info(
            cause="Powdery mildew is caused by crop-specific powdery mildew fungi.",
            symptoms=[
                "White or grey powder-like patches on leaf surfaces.",
                "Leaf yellowing or distortion may develop.",
                "Severely affected leaves may dry or become less productive."
            ],
            conditions="Humid conditions, dense foliage and poor air circulation can favour disease development.",
            prevention=[
                "Maintain appropriate plant spacing.",
                "Remove badly affected plant material.",
                "Avoid excessive nitrogen fertilisation.",
                "Use locally suitable resistant varieties where available."
            ],
            management=[
                "Monitor both upper and lower leaf surfaces.",
                "Improve airflow around plants.",
                "Remove heavily infected leaves where practical.",
                "Confirm the disease and crop-specific treatment with an expert."
            ]
        )
    ),

    # APPLE SCAB

    (
        "apple_scab",
        make_info(
            cause="Apple scab is caused by the fungus Venturia inaequalis.",
            symptoms=[
                "Olive-green to dark spots on leaves.",
                "Lesions may become darker and more noticeable with age.",
                "Fruit can develop rough, dark scabby areas."
            ],
            conditions="Wet foliage during susceptible growth periods can favour infection.",
            prevention=[
                "Remove fallen infected leaves.",
                "Maintain orchard airflow.",
                "Use healthy planting material.",
                "Consider locally recommended resistant varieties."
            ],
            management=[
                "Inspect new foliage and fruit regularly.",
                "Remove infected plant debris.",
                "Ask a horticulture specialist about locally suitable management."
            ]
        )
    ),

    # APPLE BLACK ROT

    (
        "apple_black_rot",
        make_info(
            cause="Apple black rot is associated with the fungus Botryosphaeria obtusa.",
            symptoms=[
                "Brown leaf lesions may develop with lighter centres.",
                "Fruit can develop dark rot lesions.",
                "Branches and trunks may develop cankers."
            ],
            conditions="Infected woody material and plant wounds can contribute to disease persistence.",
            prevention=[
                "Remove dead and infected branches.",
                "Remove rotting fruit and infected debris.",
                "Avoid unnecessary tree wounds.",
                "Maintain orchard sanitation."
            ],
            management=[
                "Prune affected woody tissue using clean tools.",
                "Inspect fruit and branches regularly.",
                "Seek orchard-specific advice if cankers are present."
            ]
        )
    ),

    # CEDAR APPLE RUST

    (
        "cedar_apple_rust",
        make_info(
            cause="Cedar apple rust is caused by Gymnosporangium species.",
            symptoms=[
                "Yellow-orange spots may develop on apple leaves.",
                "Spots can develop darker structures over time.",
                "Fruit may also show symptoms."
            ],
            conditions="The disease involves alternate hosts and is favoured by suitable wet weather during infection periods.",
            prevention=[
                "Use locally suitable resistant varieties where available.",
                "Remove severely affected plant debris.",
                "Monitor apple trees and alternate hosts where relevant."
            ],
            management=[
                "Obtain confirmation before attempting control.",
                "Consult a local horticulture specialist regarding alternate hosts and orchard management."
            ]
        )
    ),

    # CORN GRAY LEAF SPOT

    (
        "cercospora_leaf_spot",
        make_info(
            cause="Corn gray leaf spot is associated with Cercospora species.",
            symptoms=[
                "Long, narrow grey or tan lesions.",
                "Lesions may have defined margins and follow leaf veins.",
                "Severe disease can reduce healthy leaf area."
            ],
            conditions="Warm, humid weather, extended leaf wetness and infected crop residue may favour disease.",
            prevention=[
                "Use suitable resistant hybrids.",
                "Rotate crops where practical.",
                "Manage infected crop residue.",
                "Maintain balanced crop nutrition."
            ],
            management=[
                "Inspect lower and middle canopy leaves.",
                "Use locally recommended integrated disease management."
            ]
        )
    ),

    # CORN COMMON RUST

    (
        "common_rust",
        make_info(
            cause="Corn common rust is caused by Puccinia sorghi.",
            symptoms=[
                "Small reddish-brown to orange raised pustules on leaves.",
                "Pustules may occur on both leaf surfaces.",
                "Severe infection can reduce photosynthetic leaf area."
            ],
            conditions="Moderate temperatures, high humidity and leaf wetness may favour infection.",
            prevention=[
                "Select locally adapted resistant hybrids.",
                "Monitor crops regularly.",
                "Maintain a balanced fertilisation programme."
            ],
            management=[
                "Assess the severity across the field.",
                "Seek local advice if infection is widespread or increasing."
            ]
        )
    ),

    # CORN NORTHERN LEAF BLIGHT

    (
        "northern_leaf_blight",
        make_info(
            cause="Northern corn leaf blight is associated with Exserohilum turcicum.",
            symptoms=[
                "Long cigar-shaped grey-green to brown leaf lesions.",
                "Lesions can enlarge and merge.",
                "Severe infection can cause premature drying of leaves."
            ],
            conditions="Warm, humid weather and prolonged leaf wetness can favour infection.",
            prevention=[
                "Use suitable resistant hybrids.",
                "Rotate crops where practical.",
                "Manage infected crop residue.",
                "Maintain good field sanitation."
            ],
            management=[
                "Inspect leaves throughout the crop canopy.",
                "Seek local agricultural guidance if disease severity increases."
            ]
        )
    ),

    # APPLE BLACK ROT

    (
        "apple___black_rot",
        make_info(
            cause="Apple black rot is associated with Botryosphaeria obtusa.",
            symptoms=[
                "Brown leaf spots with lighter centres may develop.",
                "Fruit can develop dark rot lesions.",
                "Branches may develop cankers."
            ],
            conditions="Infected woody material, dead branches and wounds can contribute to disease persistence.",
            prevention=[
                "Remove dead and infected branches.",
                "Remove rotting fruit and infected debris.",
                "Maintain orchard sanitation."
            ],
            management=[
                "Prune affected woody tissue with clean tools.",
                "Inspect fruit and branches regularly.",
                "Seek local orchard management advice."
            ]
        )
    ),

    # GRAPE BLACK ROT

    (
        "grape__black_rot",
        make_info(
            cause="Grape black rot is associated with the fungus Guignardia bidwellii.",
            symptoms=[
                "Brown leaf spots that can develop dark margins.",
                "Fruit may become dark, shrivelled and mummified.",
                "Infected plant material can carry the pathogen."
            ],
            conditions="Warm, wet growing conditions can favour infection.",
            prevention=[
                "Remove mummified berries and infected debris.",
                "Maintain canopy airflow.",
                "Prune and train vines appropriately.",
                "Monitor leaves and fruit clusters."
            ],
            management=[
                "Remove infected fruit clusters where appropriate.",
                "Maintain vineyard sanitation.",
                "Seek local viticulture guidance for further treatment."
            ]
        )
    ),

    # GRAPE ESCA

    (
        "esca",
        make_info(
            cause="Esca is part of a complex of fungal trunk diseases affecting grapevines.",
            symptoms=[
                "Interveinal leaf discoloration can develop.",
                "Leaves may show characteristic striped or scorched patterns.",
                "Some vines can decline suddenly."
            ],
            conditions="Disease is associated with fungal infection and affected grapevine wood.",
            prevention=[
                "Use healthy planting material.",
                "Avoid unnecessary large pruning wounds.",
                "Sanitise pruning equipment.",
                "Remove severely affected wood according to expert guidance."
            ],
            management=[
                "Have affected vines examined by a viticulture specialist.",
                "Do not assume a leaf photograph identifies the exact trunk-disease organism."
            ]
        )
    ),

    # GRAPE LEAF BLIGHT

    (
        "isariopsis",
        make_info(
            cause="The model label associates this condition with Isariopsis leaf spot. Exact pathogen identification needs field confirmation.",
            symptoms=[
                "Dark or brown leaf lesions.",
                "Leaf yellowing and premature leaf loss may occur.",
                "Symptoms can vary with crop and growing conditions."
            ],
            conditions="Moist conditions and infected plant material may favour foliar disease development.",
            prevention=[
                "Remove infected leaves and vineyard debris.",
                "Maintain canopy airflow.",
                "Avoid unnecessary foliage wetting."
            ],
            management=[
                "Obtain expert confirmation of the causal organism.",
                "Follow locally recommended vineyard sanitation practices."
            ]
        )
    ),

    # ORANGE GREENING / HLB

    (
        "haunglongbing",
        make_info(
            cause="Citrus greening, or Huanglongbing, is associated with Candidatus Liberibacter bacteria and is spread by citrus psyllids.",
            symptoms=[
                "Uneven yellowing or blotchy mottling on leaves.",
                "Yellow shoots and declining tree vigour.",
                "Fruit may become small, misshapen or unevenly coloured."
            ],
            conditions="Spread is associated with infected planting material and insect vectors.",
            prevention=[
                "Use certified healthy citrus planting material.",
                "Monitor citrus psyllid populations.",
                "Follow local citrus health advisories.",
                "Avoid moving potentially infected planting material."
            ],
            management=[
                "Request expert or laboratory confirmation promptly.",
                "There is no simple curative spray for an infected tree.",
                "Follow state horticulture guidance for infected trees and vector management."
            ]
        )
    ),

    # PEACH BACTERIAL SPOT

    (
        "peach_bacterial_spot",
        make_info(
            cause="Peach bacterial spot is associated with Xanthomonas arboricola pv. pruni.",
            symptoms=[
                "Small dark leaf spots.",
                "Yellowing or shot-hole-like damage may occur.",
                "Fruit can develop spots or pitting."
            ],
            conditions="Wet weather and splashing water can favour infection.",
            prevention=[
                "Use healthy nursery stock.",
                "Select suitable resistant cultivars where available.",
                "Maintain good orchard sanitation.",
                "Avoid unnecessary foliage wetting."
            ],
            management=[
                "Remove severely infected plant material where practical.",
                "Obtain orchard-specific advice before selecting a treatment."
            ]
        )
    ),

    # TOMATO SEPTORIA

    (
        "septoria_leaf_spot",
        make_info(
            cause="Tomato Septoria leaf spot is caused by Septoria lycopersici.",
            symptoms=[
                "Numerous small circular leaf spots.",
                "Spots may have pale or grey centres and dark margins.",
                "Lower leaves are often affected first."
            ],
            conditions="Leaf wetness, rainfall splash and infected plant debris can favour disease spread.",
            prevention=[
                "Remove infected crop debris.",
                "Avoid overhead irrigation.",
                "Use mulch to reduce soil splash.",
                "Maintain plant spacing."
            ],
            management=[
                "Remove severely affected lower leaves.",
                "Keep foliage as dry as practical.",
                "Confirm the diagnosis if symptoms resemble early blight."
            ]
        )
    ),

    # TOMATO LEAF MOLD

    (
        "leaf_mold",
        make_info(
            cause="Tomato leaf mold is associated with the fungus Passalora fulva.",
            symptoms=[
                "Pale yellow patches may appear on upper leaf surfaces.",
                "Olive-green to grey growth may appear underneath leaves.",
                "Affected leaves can curl and dry."
            ],
            conditions="High humidity, condensation and poorly ventilated growing spaces can favour infection.",
            prevention=[
                "Increase plant spacing and ventilation.",
                "Avoid persistent leaf wetness.",
                "Remove affected leaves.",
                "Use healthy planting material."
            ],
            management=[
                "Reduce humidity where possible.",
                "Improve air movement around plants.",
                "Request confirmation if symptoms are unclear."
            ]
        )
    ),

    # TOMATO SPIDER MITES

    (
        "spider_mites",
        make_info(
            cause="Two-spotted spider mites are commonly associated with Tetranychus urticae.",
            symptoms=[
                "Tiny pale speckles on leaf surfaces.",
                "Leaves may become bronzed or yellow.",
                "Fine webbing may appear in heavier infestations.",
                "Mites are often visible on leaf undersides."
            ],
            conditions="Hot, dry conditions can favour rapid mite population growth.",
            prevention=[
                "Inspect leaf undersides regularly.",
                "Avoid unnecessary plant water stress.",
                "Conserve natural predatory insects.",
                "Avoid indiscriminate pesticide use."
            ],
            management=[
                "Confirm the presence of mites using a hand lens.",
                "Remove heavily infested leaves where practical.",
                "Consult an expert before using a registered miticide."
            ]
        )
    ),

    # TOMATO TARGET SPOT

    (
        "target_spot",
        make_info(
            cause="Tomato target spot is associated with the fungus Corynespora cassiicola.",
            symptoms=[
                "Brown circular or irregular lesions.",
                "Some lesions may show concentric rings.",
                "Leaf yellowing and premature defoliation may occur."
            ],
            conditions="Warm, humid weather and prolonged leaf wetness can favour disease.",
            prevention=[
                "Remove infected crop residue.",
                "Maintain good crop spacing.",
                "Avoid excessive foliage wetness.",
                "Monitor new growth regularly."
            ],
            management=[
                "Obtain confirmation because target spot can resemble other leaf-spot diseases.",
                "Follow locally recommended integrated disease management."
            ]
        )
    ),

    # TOMATO YELLOW LEAF CURL VIRUS

    (
        "yellow_leaf_curl",
        make_info(
            cause="Tomato yellow leaf curl disease is caused by begomoviruses and is commonly spread by whiteflies.",
            symptoms=[
                "Upward curling of leaves.",
                "Yellowing of leaf margins or young growth.",
                "Stunted plant growth and reduced fruit production."
            ],
            conditions="Virus spread is associated with viruliferous whiteflies and infected planting material.",
            prevention=[
                "Use healthy planting material.",
                "Monitor whitefly populations.",
                "Remove virus-infected plants as recommended locally.",
                "Manage weeds that can host the virus or vector."
            ],
            management=[
                "There is no curative pesticide for a plant already infected with the virus.",
                "Focus on vector management and prevention of further spread.",
                "Seek confirmation before removing valuable plants."
            ]
        )
    ),

    # TOMATO MOSAIC VIRUS

    (
        "mosaic_virus",
        make_info(
            cause="Tomato mosaic disease is associated with tomato mosaic virus and related tobamoviruses.",
            symptoms=[
                "Mottled light and dark green leaf patterns.",
                "Leaf distortion or narrowing.",
                "Reduced plant vigour may occur."
            ],
            conditions="Virus can spread through infected plant material and contaminated hands or tools.",
            prevention=[
                "Use healthy, virus-free seeds and transplants.",
                "Clean tools between plants.",
                "Wash hands before handling healthy plants.",
                "Remove infected plant debris."
            ],
            management=[
                "There is no curative pesticide for virus-infected plants.",
                "Remove infected plants as locally advised.",
                "Maintain good tool and nursery hygiene."
            ]
        )
    ),

    # STRAWBERRY LEAF SCORCH

    (
        "leaf_scorch",
        make_info(
            cause="Strawberry leaf scorch is associated with the fungus Diplocarpon earlianum.",
            symptoms=[
                "Small reddish-purple spots on leaves.",
                "Spots may enlarge and merge.",
                "Leaf margins may turn brown and scorched."
            ],
            conditions="Humid conditions and infected strawberry debris can favour disease development.",
            prevention=[
                "Use healthy planting stock.",
                "Remove infected dead leaves.",
                "Maintain suitable plant spacing.",
                "Avoid prolonged foliage wetness."
            ],
            management=[
                "Remove heavily affected leaves where practical.",
                "Maintain clean planting beds.",
                "Seek local horticulture guidance if symptoms spread."
            ]
        )
    )
]


# ----------------------------------
# LOOK UP THE MODEL PREDICTION
# ----------------------------------

def get_disease_info(class_name: str):

    if "healthy" in class_name.lower():

        return {
            "category": "Healthy",
            "cause": HEALTHY_INFO["cause"],
            "symptoms": HEALTHY_INFO["symptoms"],
            "favorable_conditions": HEALTHY_INFO["favorable_conditions"],
            "prevention": HEALTHY_INFO["prevention"],
            "management": HEALTHY_INFO["management"],
            "pesticide_note": (
                "No pesticide is recommended from a healthy-class prediction."
            ),
            "sources": []
        }

    for keyword, info in RULES:

        if keyword.lower() in class_name.lower():

            return {
                "category": "Disease guidance",
                **info
            }

    # SAFE FALLBACK FOR AN UNMATCHED CLASS

    return {
        "category": "General guidance",
        "cause": "The model identified a disease category, but detailed guidance for this specific label has not yet been added.",
        "symptoms": [
            "Compare the actual leaf symptoms with the model's predicted category.",
            "Similar symptoms can be caused by different diseases or environmental conditions."
        ],
        "favorable_conditions": (
            "The conditions depend on the crop and the actual causal organism."
        ),
        "prevention": [
            "Use healthy planting material.",
            "Inspect plants regularly.",
            "Maintain good field sanitation.",
            "Avoid excessive leaf wetness where practical."
        ],
        "management": [
            "Seek confirmation from a qualified agricultural expert.",
            "Do not apply pesticides solely from this image prediction."
        ],
        "pesticide_note": PESTICIDE_NOTE,
        "sources": []
    }