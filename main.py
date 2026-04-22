import flet as ft 
from db import main_db

def main(page: ft.Page):
    page.title = 'Список покупок'
    page.theme_mode = ft.ThemeMode.LIGHT

    shopping_list = ft.Column()
    filter_type = 'all'

    def load_items():
        shopping_list.controls.clear()
        for item_id, item_text, completed, quantity in main_db.get_items(filter_type):
            shopping_list.controls.append(view_item(item_id, item_text, completed))

    def view_item(item_id, item_text, completed=None):
        checkbox = ft.Checkbox(
            value=bool(completed),
            on_change=lambda e: toggle_item(item_id=item_id, is_completed=e.control.value)
        )

        item_field = ft.TextField(read_only=True, value=item_text, expand=True)
        
        def delete_current_item(e):
            main_db.delete_item(item_id)
            load_items()
            update_counter()

        delete_btn = ft.IconButton(icon=ft.Icons.DELETE, on_click=delete_current_item)

        return ft.Row([checkbox, item_field, delete_btn])
    
    def toggle_item(item_id, is_completed):
        main_db.update_item_status(item_id, is_completed)
        load_items()
        update_counter()

    def add_item(e):
        if item_input.value:
            item = item_input.value
            item_id = main_db.add_item(item=item)
            print(f'Товар {item} добавлен! ID: {item_id}')
            load_items()
            item_input.value = None
            update_counter()

    item_input = ft.TextField(label="Введите название товара", expand=True, on_submit=add_item)
    add_button = ft.IconButton(icon=ft.Icons.ADD, on_click=add_item)

    def set_filter(filter_value):
        nonlocal filter_type
        filter_type = filter_value
        load_items()

    filter_buttons = ft.Row([
        ft.Button('Все товары', on_click=lambda e: set_filter('all'), icon=ft.Icons.ALL_INBOX),
        ft.Button('买了', on_click=lambda e: set_filter('completed'), icon=ft.Icons.CHECK_BOX),
        ft.Button('没买', on_click=lambda e: set_filter('uncompleted'), icon=ft.Icons.WATCH),
    ], alignment=ft.MainAxisAlignment.SPACE_AROUND)

    counter_text = ft.Text('Куплено товаров: 0')

    def update_counter():
        count = main_db.count_completed_items()
        counter_text.value = f"Куплено товаров: {count}"
        page.update()

    add_row = ft.Row([item_input, add_button])

    page.add(
        add_row,
        counter_text,
        filter_buttons,
        shopping_list
    )

    load_items()
    update_counter()

if __name__ == '__main__':
    main_db.init_db()
    ft.run(main, view=ft.AppView.WEB_BROWSER)




    