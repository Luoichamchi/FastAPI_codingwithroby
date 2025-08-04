from sqlalchemy import create_engine # Dùng để tạo engine - công cụ kết nối đễn CSDL
from sqlalchemy.orm import sessionmaker # Dùng để tạo Session - là nơi thực hiện các hoạt động query, insert, update, delete
from sqlalchemy.ext.declarative import declarative_base # Dùng để tạo lớp cha (Base) cho tất cả các bảng CSDL sẽ được định nghĩa (models). SQLAlchemy dùng Base này để biết bảng nào cần tạo trong CSDL

# Khai báo chuối kết nối đến CSDL, nó cho biết đang dùng SQLite, và file CSDL là todos.db nằm cùng thưc mục với file chạy
SQLALCHEMY_DATABASE_URL = "postgresql://postgres:password@localhost:5432/TodoApplicationDatabase"


# Tạo một đối tượng Engine để SQLAlchemy kết nối với CSDL. 
# Tham số check_same_thread=False là bắt buộc với SQLite khi dùng trong FastAPI hoặc đa luồng, để tránh lỗi do SQLite mặc định không cho nhiều thread truy cập cùng một lúc
engine = create_engine(SQLALCHEMY_DATABASE_URL)


# Tạo Session (phiên làm việc với CSDL)
# autocommit=False: yêu cầu gọi session.commit() để lưu thay đổi
# autoflush=False: không tự động gửi thay đổi đến CSDL cho đến khi gọi flush() hoặc commit()
# bind=engine: session này gắn với engine vừa được khởi tạo
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


# Tạo lớp cha cho tất cả các ORM models (bảng)
Base = declarative_base()