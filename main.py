from fastapi import FastAPI, Depends, HTTPException
from schemas import TodoCreate, Todo as TodoResponse
from sqlalchemy.orm import Session
from database import SessionLocal, engine, Base
from models import Todo


Base.metadata.create_all(bind=engine)
app = FastAPI()

# Dependency for DB Session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# POST - Create todo
@app.post("/todos", response_model=TodoResponse)
def create_todo(todo: TodoCreate, db: Session = Depends(get_db)):
    db_todo = Todo(**todo.dict())
    db.add(db_todo)
    db.commit()
    db.refresh(db_todo)
    return db_todo

#GET - All Todos
@app.get("/todos",response_model = list[TodoResponse])
def read_todos(db:Session = Depends(get_db)):
    return db.query(Todo).all()

#GET - Single Todo 
@app.get("/todos/{todo_id}",response_model=TodoResponse)
def read_todo(todo_id: int,db:Session = Depends(get_db)):
    todo = db.query(Todo).filter(Todo.id == todo_id).first()
    if not todo:
        raise HTTPException(status_code = 404, detail="Todo not found")
    return todo

#PUT - Update Todo
@app.put("/todos/{todo_id}",response_model = TodoResponse)
def update_todos(todo_id :int,Updated : TodoCreate, db:Session = Depends(get_db)):
    todo = db.query(Todo).filter(Todo.id == todo_id).first()
    if not todo:
        raise HTTPException(status_code=404,detail ="Todo not found")
    for key,value in Updated.dict().items():
        setattr(todo,key,value)
    db.commit()
    db.refresh(todo)
    return todo

#DELETE - Delete Todo
@app.delete("/todos/{todo_id}")
def delete_todo(todo_id:int,db:Session= Depends(get_db)):
    todo = db.query(Todo).filter(Todo.id == todo_id).first()
    if not todo:
        raise HTTPException(status_code=404,detail="Todo not found")
    db.delete(todo)
    db.commit()
    return {"message":"Todo deleted Successfully"}