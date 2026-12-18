from db import *


def get():
    item_id = input("Input Item Id: ")
    item = get_item(item_id)
    print(f"{item['id']}\t{item['name']}\t{item['price']}\t{item['rate']}\t{get_ko_time(item['created_at'])}")


def delete():
    item_id = input("Input Item Id: ")
    try:
        delete_item(item_id)
    except:
        print("해당 ID를 찾을 수 없습니다.")
        return
    print(f"{item_id}가 삭제 완료 되었습니다.")


def update():
    item_id = input("Input Item Id: ")
    name = input("Input Name: ")
    price = int(input("Input Price: "))
    rate = float(input("Input Rate: "))
    try:
        updated_item = update_item(item_id, name, price, rate)
    except:
        print("해당 ID를 찾을 수 없습니다.")
        return
    print(f"{updated_item['id']}가 수정 완료 되었습니다.")


def create():
    name = input("Input Name: ")
    price = int(input("Input Price: "))
    rate = float(input("Input Rate: "))
    result = create_item(name, price, rate)
    print(f"{result['name']} 등록 되었습니다.")


def list():
    for item in list_items():
        created_at = get_ko_time(item['created_at'])
        print(f" {item['id']}\t{item['name']}\t{item['price']}\t{item['rate']}\t{created_at}")


def app():
    while True:
        print("Item CRUD Program")
        cmd = input("input cmd(g,d,u,c,l): ")
        if cmd == "g":
            get()
        elif cmd == "d":
            delete()
        elif cmd == "u":
            update()
        elif cmd == "c":
            create()
        elif cmd == "l":
            list()
        else:
            break


if __name__ == "__main__":
    app()