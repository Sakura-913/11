from flask import Flask, render_template, jsonify, request, session, redirect, url_for, Response
from functools import wraps
import hashlib
import random
import string
import io
from PIL import Image, ImageDraw, ImageFont
from config import Config
from database.db_pool import mysql_pool
from auth_utils import AuthUtils

app = Flask(__name__)
app.config.from_object(Config)
app.secret_key = 'your-secret-key-change-in-production'

# 配置Session
app.config['SESSION_COOKIE_NAME'] = 'medicine_warehouse_session'
app.config['SESSION_COOKIE_HTTPONLY'] = True
app.config['SESSION_COOKIE_SECURE'] = False
app.config['SESSION_COOKIE_SAMESITE'] = 'Lax'
app.config['PERMANENT_SESSION_LIFETIME'] = 3600

def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            print("[登录验证] 用户未登录，重定向到登录页面")
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

def generate_captcha():
    captcha_text = ''.join(random.choice(string.digits) for _ in range(4))
    session['captcha'] = captcha_text
    print(f"[验证码] 生成验证码: {captcha_text}")
    
    width = 120
    height = 40
    image = Image.new('RGB', (width, height), color='white')
    draw = ImageDraw.Draw(image)
    
    try:
        font = ImageFont.truetype('arial.ttf', 24)
    except:
        font = ImageFont.load_default()
    
    for i, char in enumerate(captcha_text):
        x = 20 + i * 25
        y = random.randint(5, 10)
        color = (random.randint(0, 150), random.randint(0, 150), random.randint(0, 150))
        draw.text((x, y), char, font=font, fill=color)
    
    for _ in range(5):
        x1 = random.randint(0, width)
        y1 = random.randint(0, height)
        x2 = random.randint(0, width)
        y2 = random.randint(0, height)
        draw.line([(x1, y1), (x2, y2)], fill=(random.randint(0, 200), random.randint(0, 200), random.randint(0, 200)), width=1)
    
    for _ in range(50):
        x = random.randint(0, width)
        y = random.randint(0, height)
        draw.point((x, y), fill=(random.randint(0, 200), random.randint(0, 200), random.randint(0, 200)))
    
    img_byte_arr = io.BytesIO()
    image.save(img_byte_arr, format='PNG')
    img_byte_arr = img_byte_arr.getvalue()
    
    return Response(img_byte_arr, mimetype='image/png')

@app.route('/')
@login_required
def index():
    print("[路由访问] 首页 /")
    
    # 获取药品总数
    medicine_count_sql = 'SELECT COUNT(*) as total FROM medicines'
    medicine_count = mysql_pool.execute_query(medicine_count_sql)[0]['total']
    
    # 获取仓库数量
    warehouse_count_sql = 'SELECT COUNT(*) as total FROM warehouses'
    warehouse_count = mysql_pool.execute_query(warehouse_count_sql)[0]['total']
    
    # 获取库存总量
    inventory_total_sql = 'SELECT SUM(quantity) as total FROM inventory'
    inventory_total_result = mysql_pool.execute_query(inventory_total_sql)[0]['total']
    inventory_total = inventory_total_result if inventory_total_result else 0
    
    # 获取库存总值
    inventory_value_sql = '''
        SELECT SUM(i.quantity * m.unit_price) as total
        FROM inventory i
        JOIN medicines m ON i.medicine_id = m.id
    '''
    inventory_value_result = mysql_pool.execute_query(inventory_value_sql)[0]['total']
    inventory_value = inventory_value_result if inventory_value_result else 0
    
    print(f"[统计数据] 药品总数: {medicine_count}, 仓库数量: {warehouse_count}, 库存总量: {inventory_total}, 库存总值: {inventory_value}")
    
    return render_template('index.html', 
                          title='药品管理仓库系统',
                          medicine_count=medicine_count,
                          warehouse_count=warehouse_count,
                          inventory_total=inventory_total,
                          inventory_value=inventory_value)

@app.route('/medicines')
@login_required
def medicines():
    print("[路由访问] 药品列表 /medicines")
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', Config.ITEMS_PER_PAGE, type=int)
    category = request.args.get('category', '')
    keyword = request.args.get('keyword', '')
    
    print(f"[请求参数] page={page}, per_page={per_page}, category='{category}', keyword='{keyword}'")
    
    offset = (page - 1) * per_page
    sql = 'SELECT * FROM medicines WHERE 1=1'
    params = []
    
    if category:
        sql += ' AND category = %s'
        params.append(category)
    
    if keyword:
        sql += ' AND (name LIKE %s OR code LIKE %s)'
        params.extend([f'%{keyword}%', f'%{keyword}%'])
    
    sql += ' ORDER BY id LIMIT %s OFFSET %s'
    params.extend([per_page, offset])
    
    print(f"[SQL查询] {sql}")
    print(f"[SQL参数] {params}")
    medicines_list = mysql_pool.execute_query(sql, tuple(params))
    print(f"[查询结果] 返回 {len(medicines_list)} 条药品记录")
    
    count_sql = 'SELECT COUNT(*) as total FROM medicines WHERE 1=1'
    count_params = []
    if category:
        count_sql += ' AND category = %s'
        count_params.append(category)
    if keyword:
        count_sql += ' AND (name LIKE %s OR code LIKE %s)'
        count_params.extend([f'%{keyword}%', f'%{keyword}%'])
    
    total = mysql_pool.execute_query(count_sql, tuple(count_params))[0]['total']
    medicines_list = {'data': medicines_list, 'total': total, 'page': page, 'per_page': per_page}
    
    categories = mysql_pool.execute_query('SELECT DISTINCT category FROM medicines ORDER BY category')
    
    return render_template('medicines.html', title='药品列表', medicines=medicines_list, categories=categories, 
                          current_category=category, current_keyword=keyword)

@app.route('/medicines/api')
def medicines_api():
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', Config.ITEMS_PER_PAGE, type=int)
    category = request.args.get('category', '')
    keyword = request.args.get('keyword', '')
    
    offset = (page - 1) * per_page
    sql = 'SELECT * FROM medicines WHERE 1=1'
    params = []
    
    if category:
        sql += ' AND category = %s'
        params.append(category)
    
    if keyword:
        sql += ' AND (name LIKE %s OR code LIKE %s)'
        params.extend([f'%{keyword}%', f'%{keyword}%'])
    
    sql += ' ORDER BY id LIMIT %s OFFSET %s'
    params.extend([per_page, offset])
    
    medicines_list = mysql_pool.execute_query(sql, tuple(params))
    
    count_sql = 'SELECT COUNT(*) as total FROM medicines WHERE 1=1'
    count_params = []
    if category:
        count_sql += ' AND category = %s'
        count_params.append(category)
    if keyword:
        count_sql += ' AND (name LIKE %s OR code LIKE %s)'
        count_params.extend([f'%{keyword}%', f'%{keyword}%'])
    
    total = mysql_pool.execute_query(count_sql, tuple(count_params))[0]['total']
    medicines_list = {'data': medicines_list, 'total': total, 'page': page, 'per_page': per_page}
    
    return jsonify({'success': True, 'data': medicines_list})

@app.route('/inventory')
@login_required
def inventory():
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', Config.ITEMS_PER_PAGE, type=int)
    warehouse_id = request.args.get('warehouse_id', '', type=int)
    medicine_id = request.args.get('medicine_id', '', type=int)
    
    offset = (page - 1) * per_page
    sql = '''
        SELECT i.id, m.name, m.code, m.category, w.name as warehouse_name, 
               i.quantity, i.min_stock, i.max_stock,
               CASE 
                   WHEN i.quantity <= i.min_stock THEN '库存不足'
                   WHEN i.quantity >= i.max_stock THEN '库存充足'
                   ELSE '正常'
               END as stock_status
        FROM inventory i
        JOIN medicines m ON i.medicine_id = m.id
        JOIN warehouses w ON i.warehouse_id = w.id
        WHERE 1=1
    '''
    params = []
    
    if warehouse_id:
        sql += ' AND i.warehouse_id = %s'
        params.append(warehouse_id)
    
    if medicine_id:
        sql += ' AND i.medicine_id = %s'
        params.append(medicine_id)
    
    sql += ' ORDER BY i.id LIMIT %s OFFSET %s'
    params.extend([per_page, offset])
    
    inventory_list = mysql_pool.execute_query(sql, tuple(params))
    
    count_sql = '''
        SELECT COUNT(*) as total 
        FROM inventory i
        JOIN medicines m ON i.medicine_id = m.id
        JOIN warehouses w ON i.warehouse_id = w.id
        WHERE 1=1
    '''
    count_params = []
    if warehouse_id:
        count_sql += ' AND i.warehouse_id = %s'
        count_params.append(warehouse_id)
    if medicine_id:
        count_sql += ' AND i.medicine_id = %s'
        count_params.append(medicine_id)
    
    total = mysql_pool.execute_query(count_sql, tuple(count_params))[0]['total']
    inventory_list = {'data': inventory_list, 'total': total, 'page': page, 'per_page': per_page}
    
    warehouses = mysql_pool.execute_query('SELECT * FROM warehouses ORDER BY id')
    medicines = mysql_pool.execute_query('SELECT id, name, code FROM medicines ORDER BY id')
    
    return render_template('inventory.html', title='库存管理', inventory=inventory_list, 
                          warehouses=warehouses, medicines=medicines, 
                          current_warehouse=warehouse_id, current_medicine=medicine_id)

@app.route('/inventory/api')
def inventory_api():
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', Config.ITEMS_PER_PAGE, type=int)
    warehouse_id = request.args.get('warehouse_id', '', type=int)
    medicine_id = request.args.get('medicine_id', '', type=int)
    
    offset = (page - 1) * per_page
    sql = '''
        SELECT i.id, m.name, m.code, m.category, w.name as warehouse_name, 
               i.quantity, i.min_stock, i.max_stock,
               CASE 
                   WHEN i.quantity <= i.min_stock THEN '库存不足'
                   WHEN i.quantity >= i.max_stock THEN '库存充足'
                   ELSE '正常'
               END as stock_status
        FROM inventory i
        JOIN medicines m ON i.medicine_id = m.id
        JOIN warehouses w ON i.warehouse_id = w.id
        WHERE 1=1
    '''
    params = []
    
    if warehouse_id:
        sql += ' AND i.warehouse_id = %s'
        params.append(warehouse_id)
    
    if medicine_id:
        sql += ' AND i.medicine_id = %s'
        params.append(medicine_id)
    
    sql += ' ORDER BY i.id LIMIT %s OFFSET %s'
    params.extend([per_page, offset])
    
    inventory_list = mysql_pool.execute_query(sql, tuple(params))
    
    count_sql = '''
        SELECT COUNT(*) as total 
        FROM inventory i
        JOIN medicines m ON i.medicine_id = m.id
        JOIN warehouses w ON i.warehouse_id = w.id
        WHERE 1=1
    '''
    count_params = []
    if warehouse_id:
        count_sql += ' AND i.warehouse_id = %s'
        count_params.append(warehouse_id)
    if medicine_id:
        count_sql += ' AND i.medicine_id = %s'
        count_params.append(medicine_id)
    
    total = mysql_pool.execute_query(count_sql, tuple(count_params))[0]['total']
    inventory_list = {'data': inventory_list, 'total': total, 'page': page, 'per_page': per_page}
    
    return jsonify({'success': True, 'data': inventory_list})

@app.route('/inbound')
@login_required
def inbound():
    warehouses = mysql_pool.execute_query('SELECT * FROM warehouses ORDER BY id')
    medicines = mysql_pool.execute_query('SELECT id, name, code FROM medicines ORDER BY id')
    return render_template('inbound.html', title='药品入库', warehouses=warehouses, medicines=medicines)

@app.route('/inbound', methods=['POST'])
def inbound_post():
    print("[API访问] 药品入库 POST /inbound")
    data = request.json
    medicine_id = data.get('medicine_id')
    warehouse_id = data.get('warehouse_id')
    quantity = data.get('quantity')
    batch_no = data.get('batch_no', '')
    supplier = data.get('supplier', '')
    operator = data.get('operator', '系统')
    remark = data.get('remark', '')
    
    print(f"[入库参数] medicine_id={medicine_id}, warehouse_id={warehouse_id}, quantity={quantity}")
    print(f"[入库参数] batch_no='{batch_no}', supplier='{supplier}', operator='{operator}', remark='{remark}'")
    
    try:
        print("[调用存储过程] sp_medicine_inbound")
        result = mysql_pool.call_procedure('sp_medicine_inbound', 
                                          (medicine_id, warehouse_id, quantity, batch_no, supplier, operator, remark))
        print(f"[存储过程结果] {result}")
        return jsonify({'success': True, 'message': '入库成功'})
    except Exception as e:
        print(f"[入库错误] {type(e).__name__}: {e}")
        return jsonify({'success': False, 'message': str(e)})

@app.route('/outbound')
@login_required
def outbound():
    warehouses = mysql_pool.execute_query('SELECT * FROM warehouses ORDER BY id')
    medicines = mysql_pool.execute_query('SELECT id, name, code FROM medicines ORDER BY id')
    return render_template('outbound.html', title='药品出库', warehouses=warehouses, medicines=medicines)

@app.route('/outbound', methods=['POST'])
def outbound_post():
    print("[API访问] 药品出库 POST /outbound")
    data = request.json
    medicine_id = data.get('medicine_id')
    warehouse_id = data.get('warehouse_id')
    quantity = data.get('quantity')
    receiver = data.get('receiver', '')
    purpose = data.get('purpose', '')
    operator = data.get('operator', '系统')
    remark = data.get('remark', '')
    
    print(f"[出库参数] medicine_id={medicine_id}, warehouse_id={warehouse_id}, quantity={quantity}")
    print(f"[出库参数] receiver='{receiver}', purpose='{purpose}', operator='{operator}', remark='{remark}'")
    
    try:
        print("[调用存储过程] sp_medicine_outbound")
        result = mysql_pool.call_procedure('sp_medicine_outbound', 
                                          (medicine_id, warehouse_id, quantity, receiver, purpose, operator, remark))
        print(f"[存储过程结果] {result}")
        return jsonify({'success': True, 'message': '出库成功'})
    except Exception as e:
        print(f"[出库错误] {type(e).__name__}: {e}")
        return jsonify({'success': False, 'message': str(e)})

@app.route('/records')
@login_required
def records():
    record_type = request.args.get('type', 'inbound')
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', Config.ITEMS_PER_PAGE, type=int)
    
    if record_type == 'inbound':
        sql = '''
            SELECT ir.*, m.name as medicine_name, w.name as warehouse_name
            FROM inbound_records ir
            JOIN medicines m ON ir.medicine_id = m.id
            JOIN warehouses w ON ir.warehouse_id = w.id
            ORDER BY ir.created_at DESC
            LIMIT %s OFFSET %s
        '''
        offset = (page - 1) * per_page
        records = mysql_pool.execute_query(sql, (per_page, offset))
        
        count_sql = 'SELECT COUNT(*) as total FROM inbound_records'
        total = mysql_pool.execute_query(count_sql)[0]['total']
    else:
        sql = '''
            SELECT obr.*, m.name as medicine_name, w.name as warehouse_name
            FROM outbound_records obr
            JOIN medicines m ON obr.medicine_id = m.id
            JOIN warehouses w ON obr.warehouse_id = w.id
            ORDER BY obr.created_at DESC
            LIMIT %s OFFSET %s
        '''
        offset = (page - 1) * per_page
        records = mysql_pool.execute_query(sql, (per_page, offset))
        
        count_sql = 'SELECT COUNT(*) as total FROM outbound_records'
        total = mysql_pool.execute_query(count_sql)[0]['total']
    
    records_list = {'data': records, 'total': total, 'page': page, 'per_page': per_page}
    
    return render_template('records.html', title='出入库记录', records=records_list, record_type=record_type)

@app.route('/records/api')
def records_api():
    record_type = request.args.get('type', 'inbound')
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', Config.ITEMS_PER_PAGE, type=int)
    
    if record_type == 'inbound':
        sql = '''
            SELECT ir.*, m.name as medicine_name, w.name as warehouse_name
            FROM inbound_records ir
            JOIN medicines m ON ir.medicine_id = m.id
            JOIN warehouses w ON ir.warehouse_id = w.id
            ORDER BY ir.created_at DESC
            LIMIT %s OFFSET %s
        '''
        offset = (page - 1) * per_page
        records = mysql_pool.execute_query(sql, (per_page, offset))
        
        count_sql = 'SELECT COUNT(*) as total FROM inbound_records'
        total = mysql_pool.execute_query(count_sql)[0]['total']
    else:
        sql = '''
            SELECT obr.*, m.name as medicine_name, w.name as warehouse_name
            FROM outbound_records obr
            JOIN medicines m ON obr.medicine_id = m.id
            JOIN warehouses w ON obr.warehouse_id = w.id
            ORDER BY obr.created_at DESC
            LIMIT %s OFFSET %s
        '''
        offset = (page - 1) * per_page
        records = mysql_pool.execute_query(sql, (per_page, offset))
        
        count_sql = 'SELECT COUNT(*) as total FROM outbound_records'
        total = mysql_pool.execute_query(count_sql)[0]['total']
    
    records_list = {'data': records, 'total': total, 'page': page, 'per_page': per_page}
    
    return jsonify({'success': True, 'data': records_list})

@app.route('/about')
def about():
    return render_template('about.html', title='关于系统')

@app.route('/login')
def login():
    print("[路由访问] 登录页面 /login")
    if 'user_id' in session:
        return redirect(url_for('index'))
    return render_template('login.html', title='用户登录')

@app.route('/login', methods=['POST'])
def login_post():
    print("[API访问] 用户登录 POST /login")
    data = request.json
    username = data.get('username')
    password = data.get('password')
    captcha = data.get('captcha')
    
    print(f"[登录参数] username={username}, captcha={captcha}")
    
    if 'captcha' not in session:
        print("[登录错误] 验证码已过期")
        return jsonify({'success': False, 'message': '验证码已过期，请刷新验证码'})
    
    if captcha.upper() != session['captcha'].upper():
        print("[登录错误] 验证码错误")
        return jsonify({'success': False, 'message': '验证码错误'})
    
    try:
        print("[数据库查询] 查询用户信息")
        sql = 'SELECT * FROM users WHERE username = %s'
        print(f"[SQL查询] {sql}")
        users = mysql_pool.execute_query(sql, (username,))
        
        if not users:
            print("[登录错误] 用户不存在")
            return jsonify({'success': False, 'message': '用户名或密码错误'})
        
        user = users[0]
        print(f"[用户信息] 用户ID: {user['id']}, 用户名: {user['username']}")
        
        if password != user['password']:
            print("[登录错误] 密码错误")
            return jsonify({'success': False, 'message': '用户名或密码错误'})
        
        session['user_id'] = user['id']
        session['username'] = user['username']
        session['role'] = user['role']
        
        print(f"[登录成功] 用户 {username} 登录成功")
        
        return jsonify({'success': True, 'message': '登录成功'})
        
    except Exception as e:
        print(f"[登录错误] {type(e).__name__}: {e}")
        return jsonify({'success': False, 'message': '登录失败，请稍后重试'})

@app.route('/register')
def register():
    print("[路由访问] 注册页面 /register")
    if 'user_id' in session:
        return redirect(url_for('index'))
    return render_template('register.html', title='用户注册')

@app.route('/register', methods=['POST'])
def register_post():
    print("[API访问] 用户注册 POST /register")
    data = request.json
    username = data.get('username')
    password = data.get('password')
    captcha = data.get('captcha')
    
    print(f"[注册参数] username={username}")
    
    if 'captcha' not in session:
        print("[注册错误] 验证码已过期")
        return jsonify({'success': False, 'message': '验证码已过期，请刷新验证码'})
    
    if captcha.upper() != session['captcha'].upper():
        print("[注册错误] 验证码错误")
        return jsonify({'success': False, 'message': '验证码错误'})
    
    try:
        print("[数据库查询] 检查用户名是否已存在")
        check_sql = 'SELECT id FROM users WHERE username = %s'
        existing_users = mysql_pool.execute_query(check_sql, (username,))
        
        if existing_users:
            print("[注册错误] 用户名已存在")
            return jsonify({'success': False, 'message': '用户名已存在'})
        
        print("[密码处理] 直接存储密码")
        
        print("[数据库插入] 插入新用户")
        insert_sql = '''
            INSERT INTO users (username, password, role)
            VALUES (%s, %s, %s)
        '''
        user_id = mysql_pool.execute_insert(
            insert_sql,
            (username, password, 'user')
        )
        
        print(f"[注册成功] 新用户ID: {user_id}")
        return jsonify({'success': True, 'message': '注册成功，请登录'})
        
    except Exception as e:
        print(f"[注册错误] {type(e).__name__}: {e}")
        return jsonify({'success': False, 'message': '注册失败，请稍后重试'})

@app.route('/captcha')
def captcha():
    print("[路由访问] 验证码生成 /captcha")
    return generate_captcha()

@app.route('/export/<data_type>')
@login_required
def export_data(data_type):
    """
    数据导出功能
    支持导出药品、库存、入库记录、出库记录
    """
    print(f"[数据导出] 开始导出 {data_type} 数据")
    
    from utils.export import DataExporter
    
    try:
        if data_type == 'medicines':
            sql = 'SELECT * FROM medicines ORDER BY created_at DESC'
            data = mysql_pool.execute_query(sql)
            
            headers = ['ID', '药品名称', '药品编码', '分类', '规格', '生产厂家', 
                      '单价', '单位', '有效期', '存储条件', '描述', '创建时间']
            
            export_data = []
            for item in data:
                export_data.append({
                    'ID': item['id'],
                    '药品名称': item['name'],
                    '药品编码': item['code'],
                    '分类': item['category'],
                    '规格': item.get('specification', ''),
                    '生产厂家': item.get('manufacturer', ''),
                    '单价': item.get('unit_price', ''),
                    '单位': item.get('unit', ''),
                    '有效期': str(item.get('expiry_date', '')),
                    '存储条件': item.get('storage_condition', ''),
                    '描述': item.get('description', ''),
                    '创建时间': str(item.get('created_at', ''))
                })
            
            return DataExporter.export_to_excel(export_data, '药品列表', headers)
        
        elif data_type == 'inventory':
            sql = '''
                SELECT i.*, m.name as medicine_name, m.code as medicine_code,
                       w.name as warehouse_name
                FROM inventory i
                LEFT JOIN medicines m ON i.medicine_id = m.id
                LEFT JOIN warehouses w ON i.warehouse_id = w.id
                ORDER BY i.updated_at DESC
            '''
            data = mysql_pool.execute_query(sql)
            
            headers = ['ID', '药品名称', '药品编码', '仓库名称', '库存数量', 
                      '最小库存', '最大库存', '更新时间']
            
            export_data = []
            for item in data:
                export_data.append({
                    'ID': item['id'],
                    '药品名称': item.get('medicine_name', ''),
                    '药品编码': item.get('medicine_code', ''),
                    '仓库名称': item.get('warehouse_name', ''),
                    '库存数量': item['quantity'],
                    '最小库存': item['min_stock'],
                    '最大库存': item['max_stock'],
                    '更新时间': str(item.get('updated_at', ''))
                })
            
            return DataExporter.export_to_excel(export_data, '库存列表', headers)
        
        elif data_type == 'inbound':
            sql = '''
                SELECT ir.*, m.name as medicine_name, m.code as medicine_code,
                       w.name as warehouse_name
                FROM inbound_records ir
                LEFT JOIN medicines m ON ir.medicine_id = m.id
                LEFT JOIN warehouses w ON ir.warehouse_id = w.id
                ORDER BY ir.created_at DESC
            '''
            data = mysql_pool.execute_query(sql)
            
            headers = ['ID', '药品名称', '药品编码', '仓库名称', '入库数量', 
                      '批次号', '供应商', '操作员', '备注', '入库时间']
            
            export_data = []
            for item in data:
                export_data.append({
                    'ID': item['id'],
                    '药品名称': item.get('medicine_name', ''),
                    '药品编码': item.get('medicine_code', ''),
                    '仓库名称': item.get('warehouse_name', ''),
                    '入库数量': item['quantity'],
                    '批次号': item.get('batch_no', ''),
                    '供应商': item.get('supplier', ''),
                    '操作员': item.get('operator', ''),
                    '备注': item.get('remark', ''),
                    '入库时间': str(item.get('created_at', ''))
                })
            
            return DataExporter.export_to_excel(export_data, '入库记录', headers)
        
        elif data_type == 'outbound':
            sql = '''
                SELECT obr.*, m.name as medicine_name, m.code as medicine_code,
                       w.name as warehouse_name
                FROM outbound_records obr
                LEFT JOIN medicines m ON obr.medicine_id = m.id
                LEFT JOIN warehouses w ON obr.warehouse_id = w.id
                ORDER BY obr.created_at DESC
            '''
            data = mysql_pool.execute_query(sql)
            
            headers = ['ID', '药品名称', '药品编码', '仓库名称', '出库数量', 
                      '接收方', '用途', '操作员', '备注', '出库时间']
            
            export_data = []
            for item in data:
                export_data.append({
                    'ID': item['id'],
                    '药品名称': item.get('medicine_name', ''),
                    '药品编码': item.get('medicine_code', ''),
                    '仓库名称': item.get('warehouse_name', ''),
                    '出库数量': item['quantity'],
                    '接收方': item.get('receiver', ''),
                    '用途': item.get('purpose', ''),
                    '操作员': item.get('operator', ''),
                    '备注': item.get('remark', ''),
                    '出库时间': str(item.get('created_at', ''))
                })
            
            return DataExporter.export_to_excel(export_data, '出库记录', headers)
        
        else:
            return jsonify({'success': False, 'message': '不支持的数据类型'})
    
    except Exception as e:
        print(f"[数据导出错误] {type(e).__name__}: {e}")
        return jsonify({'success': False, 'message': f'导出失败: {str(e)}'})

@app.route('/logout')
def logout():
    print("[路由访问] 用户登出 /logout")
    username = session.get('username', '未知用户')
    session.clear()
    print(f"[登出成功] 用户 {username} 已登出")
    return redirect(url_for('login'))

if __name__ == '__main__':
    print("=" * 60)
    print("药品管理仓库系统 - Flask应用启动")
    print("=" * 60)
    print(f"[配置信息]")
    print(f"  数据库主机: {Config.MYSQL_HOST}")
    print(f"  数据库端口: {Config.MYSQL_PORT}")
    print(f"  数据库名称: {Config.MYSQL_DATABASE}")
    print(f"  数据库字符集: {Config.MYSQL_CHARSET}")
    print(f"  调试模式: True")
    print(f"  监听地址: 0.0.0.0")
    print(f"  监听端口: 5000")
    print("=" * 60)
    print("[启动信息] Flask开发服务器正在启动...")
    print("[访问地址] http://localhost:5000")
    print("=" * 60)
    app.run(debug=False, host='0.0.0.0', port=5000)
