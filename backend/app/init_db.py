from sqlalchemy.orm import Session
from app.database import engine, Base, SessionLocal
from app.models.user import User
from app.models.role import Role
from app.models.menu import Menu
from app.models.config import Config
import bcrypt

def init_database():
    # 创建所有表
    Base.metadata.create_all(bind=engine)
    
    # 创建数据库会话
    db = SessionLocal()
    
    try:
        # 初始化角色
        roles = [
            {"name": "超级管理员", "code": "admin"},
            {"name": "普通用户", "code": "user"}
        ]
        
        for role_data in roles:
            role = db.query(Role).filter(Role.code == role_data["code"]).first()
            if not role:
                role = Role(**role_data)
                db.add(role)
        
        # 初始化菜单
        menus = [
            {"name": "首页", "path": "/dashboard", "component": "dashboard/index.vue", "icon": "layui-icon-home", "parent_id": None, "order": 1},
            {"name": "用户管理", "path": "/user", "component": "user/index.vue", "icon": "layui-icon-user", "parent_id": None, "order": 2},
            {"name": "角色管理", "path": "/role", "component": "role/index.vue", "icon": "layui-icon-group", "parent_id": None, "order": 3},
            {"name": "菜单管理", "path": "/menu", "component": "menu/index.vue", "icon": "layui-icon-menu", "parent_id": None, "order": 4},
            {"name": "日志管理", "path": "/log", "component": "log/index.vue", "icon": "layui-icon-log", "parent_id": None, "order": 5},
            {"name": "系统配置", "path": "/config", "component": "config/index.vue", "icon": "layui-icon-set", "parent_id": None, "order": 6}
        ]
        
        for menu_data in menus:
            menu = db.query(Menu).filter(Menu.path == menu_data["path"]).first()
            if not menu:
                menu = Menu(**menu_data)
                db.add(menu)
        
        # 初始化系统配置
        configs = [
            {"key": "app_name", "value": "后台管理系统", "name": "应用名称", "description": "系统显示的应用名称"},
            {"key": "app_version", "value": "1.0.0", "name": "应用版本", "description": "系统版本号"},
            {"key": "login_attempts", "value": "5", "name": "登录尝试次数", "description": "登录失败最大尝试次数"},
            {"key": "session_timeout", "value": "30", "name": "会话超时时间", "description": "会话超时时间（分钟）"}
        ]
        
        for config_data in configs:
            config = db.query(Config).filter(Config.key == config_data["key"]).first()
            if not config:
                config = Config(**config_data)
                db.add(config)
        
        # 初始化超级管理员用户
        admin_user = db.query(User).filter(User.username == "admin").first()
        if not admin_user:
            # 确保密码长度不超过72字节
            password = "123456"[:72]
            hashed_password = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
            admin_user = User(
                username="admin",
                password=hashed_password,
                name="超级管理员",
                email="admin@example.com",
                role_id=1,  # 超级管理员角色
                status=True
            )
            db.add(admin_user)
        
        # 提交所有更改
        db.commit()
        print("数据库初始化完成")
        
    except Exception as e:
        print(f"数据库初始化失败: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    init_database()