import base64

def hex_to_fhq_with_base64(hex_string):
    # Преобразуем шестнадцатеричную строку в байты
    bytes_data = bytes.fromhex(hex_string)
    
    # Декодируем байты в текст (UTF-8)
    decoded_text = bytes_data.decode('utf-8')
    
    # Декодируем Base64 (если это Base64)
    try:
        base64_decoded = base64.b64decode(decoded_text).decode('utf-8')
        formatted_text = f"FHQ{{{base64_decoded}}}"
    except:
        formatted_text = f"FHQ{{{decoded_text}}}"
    
    return formatted_text


hex_string = '4E6D4E6B4D7A55314E6D526C596A426B59545530596D4E684D445977596A526A4D7A6B304E7A6B344D7A6B3D'
# Преобразуем и выводим результат
result = hex_to_fhq_with_base64(hex_string)
print(result)