from sqlmodel import SQLModel, Session, create_engine, select, Field


# string connection
DB_URL = 'mysql+pymysql://root@localhost:3306/names'

engine = create_engine(DB_URL)


class User(SQLModel, table=True):
    __tablename__ = 'users'
    id : int | None = Field(primary_key=True)
    username : str = Field(min_length=2)



SQLModel.metadata.create_all(engine)

#  CREATE
with Session(engine) as session:
     user = User(username="Hanan")
     session.add(user)
     session.commit()
     session.refresh(user)
     print(user)

# GET1
with Session(engine) as session:
    # print(session.get(User, 1)) 

# GET2 
    # user = session.exec(select(User).where(User.id<=3)).first()
    # print(user)

# UPDATE
    # user1 = session.exec(select(User).where(User.id==1)).first()
    # user1.username = 'David'
    # session.add(user1)
    # session.commit()


    user1 = session.exec(select(User).where(User.id==1)).first()
    user1.username = 'David'
    session.delete(user1)
    session.commit()


