PROVINCES = ["Luanda"]

INSTITUTIONS = [
    {
        "name": "Universidade Agostinho Neto",
        "type": "universidade",
        "is_public": True,
        "description": "Universidade pública, com vários campus em Luanda.",
        "website": "https://uan.ao",
        "campuses": [
            {
                "name": "Faculdade de Medicina",
                "province": "Luanda",
                "phone": "924535230",
                "courses": [
                    {"name": "Medicina", "level": "superior",
                     "area": "Saúde", "duration_months": 72},
                ],
            },
            {
                "name": "Faculdade de Engenharia",
                "province": "Luanda",
                "municipality": "Ingombota",
                "phone": "924535230",
                "courses": [
                    {"name": "Engenharia Informática", "level": "superior",
                     "area": "Engenharia e Tecnologia", "duration_months": 60},
                ],
            },
        ],
    },
    {
        "name": "Instituto das Ciências da Saúde",
        "type": "instituto_superior",
        "is_public": True,
        "description": "Instituto público com cursos da área da saúde.",
        "campuses": [
            {
                "name": "ICISA",
                "province": "Luanda",
                "phone": "924535230",
                "courses": [
                    {"name": "Enfermagem", "level": "superior",
                     "area": "Saúde", "duration_months": 66},
                    {"name": "Análises Clínicas", "level": "superior",
                     "area": "Saúde", "duration_months": 66},
                    {"name": "Farmácia", "level": "superior",
                     "area": "Saúde", "duration_months": 66},
                ],
            },
        ],
    },
    {
        "name": "Universidade Católica de Angola",
        "type": "universidade",
        "is_public": False,
        "description": "Universidade privada.",
        "website": "https://ucan.edu",
        "campuses": [
            {
                "name": "UCAN",
                "province": "Luanda",
                "municipality": "Ingombota",
                "neighborhood": "Largo das Escolas",
                "courses": [
                    {"name": "Direito", "level": "superior",
                     "area": "Direito", "duration_months": 36},
                ],
            },
        ],
    },
    {
        "name": "Magistério Mutu-Ya-kevela",
        "type": "instituto_medio",
        "is_public": True,
        "description": "Formação de professores para o ensino primário e I ciclo do secundário.",
        "campuses": [
            {
                "name": "Sede",
                "province": "Luanda",
                "municipality": "Ingombota",
                "address": "Avenida Lenine",
                "courses": [
                    {"name": "Biologia", "level": "medio",
                     "area": "Educação", "duration_months": 44},
                    {"name": "Química", "level": "medio",
                     "area": "Educação", "duration_months": 44},
                    {"name": "Geografia", "level": "medio",
                     "area": "Educação", "duration_months": 44},
                    {"name": "História", "level": "medio",
                     "area": "Educação", "duration_months": 44},
                    {"name": "Inglês", "level": "medio",
                     "area": "Educação", "duration_months": 44},
                    {"name": "Língua Portuguesa", "level": "medio",
                     "area": "Educação", "duration_months": 44},
                    {"name": "Matemática", "level": "medio",
                     "area": "Educação", "duration_months": 44},
                    {"name": "Física", "level": "medio",
                     "area": "Educação", "duration_months": 44},
                    {"name": "Ensino Primário", "level": "medio",
                     "area": "Educação", "duration_months": 44},
                    {"name": "Pré-Escolar", "level": "medio",
                     "area": "Educação", "duration_months": 44},
                ],
            },
        ],
    },
]