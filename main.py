import flet as ft

def main(page: ft.Page):
    page.title = "Cписок покупок"
    
    text_field = ft.Text("Поле ввода для нового товара")
    goods_history = []
    history = ft.Text("История наименований товаров:")
    
    def click_button(_):
        name = goods_input.value.strip()
        
        if name:
            goods_history.append(name)
            history.value = "История товаров\n" + "\n".join(goods_history)
            print(goods_history)
        else:
            text_field.value = 'Пожалуйста введите наименование товара'
        
        goods_input.value = ""
        page.update()
    
    
    goods_input = ft.TextField(label="Введите наименование товара:", on_submit=click_button)
    button = ft.ElevatedButton('Добавить', on_click=click_button)
    
    page.add(text_field, goods_input, button, history)
    
    
    
ft.app(target=main)