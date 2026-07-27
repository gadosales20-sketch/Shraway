from flask import Flask, render_template_string, request, jsonify

app = Flask(__name__)

# ضع كود الـ HTML الخاص بك هنا بدلاً من النصوص الإرشادية
HTML_MENU = """
<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
    <meta charset="UTF-8">
    <title>الشعراوي | Sharawy Digital Menu</title>
</head>
<body>
    <h1>مطعم الشعراوي</h1>
    <p>تم استبدال هذا الجزء بكود الـ HTML الخاص بك بالكامل.</p>
</body>
</html>
"""

# قائمة لتخزين الطلبات مؤقتًا في الذاكرة (يمكن ربطها بداتابيز لاحقًا)
orders_db = []

@app.route('/')
def index():
    # يعرض صفحة المنيو للعميل
    return render_template_string(HTML_MENU)

@app.route('/api/order', methods=['POST'])
def receive_order():
    # استقبال الطلبات من الواجهة البرمجية
    data = request.json
    if not data or 'name' not in data or 'phone' not in data:
        return jsonify({"status": "error", "message": "بيانات غير مكتملة"}), 400
    
    order_id = len(orders_db) + 1
    order_entry = {
        "id": order_id,
        "customer": data.get('name'),
        "phone": data.get('phone'),
        "address": data.get('address'),
        "order_type": data.get('order_type'),
        "items": data.get('items', []),
        "total": data.get('total'),
        "note": data.get('note')
    }
    
    orders_db.append(order_entry)
    return jsonify({"status": "success", "message": "تم استقبال الطلب بنجاح", "order_id": order_id}), 201

@app.route('/api/orders', methods=['GET'])
def get_orders():
    # لوحة تحكم مصغرة لعرض الطلبات للمطعم
    return jsonify({"total_orders": len(orders_db), "orders": orders_db})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)