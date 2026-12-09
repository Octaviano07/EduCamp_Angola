from app import create_app
from app.extensions import db
from app.models import Province, Institution, Campus, Course, Offering
from seed_data import PROVINCES, INSTITUTIONS


def get_or_create(model, defaults=None, **filters):
    obj = model.query.filter_by(**filters).first()
    if obj:
        return obj
    obj = model(**filters, **(defaults or {}))
    db.session.add(obj)
    db.session.flush()
    return obj


def run():
    for name in PROVINCES:
        get_or_create(Province, name=name)

    for inst_data in INSTITUTIONS:
        institution = get_or_create(
            Institution,
            name=inst_data["name"],
            defaults={
                "institution_type": inst_data["type"],
                "is_public": inst_data["is_public"],
                "description": inst_data.get("description"),
                "website": inst_data.get("website"),
                "facebook": inst_data.get("facebook"),
                "instagram": inst_data.get("instagram"),
            },
        )

        for camp_data in inst_data["campuses"]:
            province = Province.query.filter_by(name=camp_data["province"]).one()
            campus = get_or_create(
                Campus,
                institution_id=institution.id,
                name=camp_data["name"],
                defaults={
                    "province_id": province.id,
                    "municipality": camp_data.get("municipality"),
                    "neighborhood": camp_data.get("neighborhood"),
                    "address": camp_data.get("address"),
                    "landmark": camp_data.get("landmark"),
                    "phone": camp_data.get("phone"),
                },
            )

            for c in camp_data["courses"]:
                course = get_or_create(
                    Course,
                    name=c["name"],
                    level=c["level"],
                    defaults={"area": c.get("area")},
                )
                get_or_create(
                    Offering,
                    campus_id=campus.id,
                    course_id=course.id,
                    defaults={"duration_months": c.get("duration_months")},
                )

    db.session.commit()
    print("Dados inseridos com sucesso.")


if __name__ == "__main__":
    app = create_app()
    with app.app_context():
        db.create_all()
        run()