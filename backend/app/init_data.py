"""
初始化数据库：创建数据库、表，并插入初始数据。
用法：cd backend && python -m app.init_data
"""
import pymysql
from app.config import DB_NAME, DB_SKIP_CREATE_DATABASE, pymysql_connect_kwargs
from app.database import engine, SessionLocal, Base
from app.models import User, Institution, CheckupCategory, CheckupItem
from app.auth import hash_password


def create_database():
    if DB_SKIP_CREATE_DATABASE:
        print(f"[SKIP] 使用已有数据库 {DB_NAME}（DB_SKIP_CREATE_DATABASE=true）")
        return
    conn = pymysql.connect(**pymysql_connect_kwargs())
    cursor = conn.cursor()
    cursor.execute(
        f"CREATE DATABASE IF NOT EXISTS {DB_NAME} "
        "DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci"
    )
    conn.commit()
    conn.close()
    print(f"[OK] 数据库 {DB_NAME} 已就绪")


def create_tables():
    Base.metadata.create_all(bind=engine)
    print("[OK] 所有表已创建")


def seed_data():
    db = SessionLocal()

    if db.query(User).filter(User.username == "admin").first():
        print("[SKIP] 初始数据已存在，跳过")
        db.close()
        return

    admin = User(
        username="admin",
        password_hash=hash_password("admin123"),
        real_name="系统管理员",
        gender="male",
        role="admin",
    )
    db.add(admin)

    demo_user = User(
        username="demo",
        password_hash=hash_password("demo123"),
        real_name="演示用户",
        gender="male",
        role="user",
    )
    db.add(demo_user)

    institutions_data = [
        ("上海美年大健康体检中心(小木桥分院)", "徐汇区小木桥路251号天亿大厦1-3楼", "64031188", "徐汇区", "private"),
        ("上海美年大健康体检中心(嘉定分院)", "嘉定区洪德路202号", "59575300", "嘉定区", "private"),
        ("上海美年大健康体检中心(齐鲁分院)", "浦东新区东方路836号3-4楼", "60453691", "浦东新区", "private"),
        ("上海美年大健康体检中心(虹桥分院)", "闵行区申滨路88号2楼", "62210962", "闵行区", "private"),
        ("上海美年大健康体检中心(天山分院)", "长宁区天山路8号1-2楼", "62900333", "长宁区", "private"),
        ("上海大学校医院", "宝山区上大路99号", "66132000", "宝山区", "public"),
        ("上海市第一人民医院", "虹口区武进路85号", "63240090", "虹口区", "public"),
        ("复旦大学附属中山医院", "徐汇区枫林路180号", "64041990", "徐汇区", "public"),
    ]
    for name, addr, phone, district, itype in institutions_data:
        db.add(Institution(name=name, address=addr, phone=phone, district=district, type=itype))

    categories_items = [
        ("一般检查", 1, [
            ("身高", "cm", 150, 190, "quantitative"),
            ("体重", "kg", 45, 85, "quantitative"),
            ("体重指数(BMI)", "kg/m²", 18.5, 24.9, "quantitative"),
            ("收缩压", "mmHg", 90, 140, "quantitative"),
            ("舒张压", "mmHg", 60, 90, "quantitative"),
            ("脉搏", "次/分", 60, 100, "quantitative"),
        ]),
        ("血常规", 2, [
            ("白细胞计数", "10⁹/L", 3.5, 9.5, "quantitative"),
            ("红细胞计数", "10¹²/L", 3.8, 5.8, "quantitative"),
            ("血红蛋白", "g/L", 115, 175, "quantitative"),
            ("血小板计数", "10⁹/L", 125, 350, "quantitative"),
        ]),
        ("尿常规", 3, [
            ("尿蛋白", "", None, None, "qualitative"),
            ("尿糖", "", None, None, "qualitative"),
            ("尿隐血", "", None, None, "qualitative"),
        ]),
        ("肝功能", 4, [
            ("丙氨酸氨基转氨酶(ALT)", "U/L", 0, 40, "quantitative"),
            ("谷草转氨酶(AST)", "U/L", 0, 40, "quantitative"),
            ("总胆红素(TBil)", "μmol/L", 0, 26, "quantitative"),
            ("谷氨酰转肽酶(GGT)", "U/L", 0, 60, "quantitative"),
            ("碱性磷酸酶(ALP)", "U/L", 45, 125, "quantitative"),
        ]),
        ("血脂", 5, [
            ("总胆固醇(TC)", "mmol/L", 0, 5.18, "quantitative"),
            ("甘油三酯(TG)", "mmol/L", 0, 1.7, "quantitative"),
            ("高密度脂蛋白(HDL)", "mmol/L", 1.04, 1.55, "quantitative"),
            ("低密度脂蛋白(LDL)", "mmol/L", 0, 3.37, "quantitative"),
        ]),
        ("肾功能", 6, [
            ("尿素氮", "mmol/L", 2.6, 7.5, "quantitative"),
            ("肌酐", "μmol/L", 57, 111, "quantitative"),
            ("尿酸(UA)", "μmol/L", 155, 428, "quantitative"),
        ]),
        ("血糖", 7, [
            ("空腹血糖", "mmol/L", 3.9, 6.1, "quantitative"),
        ]),
        ("肿瘤标志物", 8, [
            ("甲胎蛋白(AFP)", "ng/mL", 0, 7, "quantitative"),
            ("癌胚抗原(CEA)", "ng/mL", 0, 5, "quantitative"),
            ("糖类抗原CA-199", "U/mL", 0, 27, "quantitative"),
            ("糖类抗原CA-125", "U/mL", 0, 35, "quantitative"),
            ("糖类抗原CA-153", "U/mL", 0, 31.3, "quantitative"),
        ]),
        ("甲状腺功能", 9, [
            ("T3", "nmol/L", 1.3, 3.1, "quantitative"),
            ("T4", "nmol/L", 66, 181, "quantitative"),
            ("TSH", "μIU/mL", 0.27, 4.2, "quantitative"),
        ]),
    ]

    for cat_name, sort_order, items in categories_items:
        cat = CheckupCategory(name=cat_name, sort_order=sort_order)
        db.add(cat)
        db.flush()
        for item_name, unit, ref_low, ref_high, item_type in items:
            db.add(CheckupItem(
                category_id=cat.id,
                name=item_name,
                unit=unit,
                reference_low=ref_low,
                reference_high=ref_high,
                item_type=item_type,
            ))

    db.commit()
    db.close()
    print("[OK] 初始数据已插入（管理员: admin/admin123, 演示用户: demo/demo123）")


if __name__ == "__main__":
    create_database()
    create_tables()
    seed_data()
    print("\n数据库初始化完成！")
