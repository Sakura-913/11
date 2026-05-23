"""
验证码生成模块
提供验证码生成和图片生成功能
"""
import random
import string
import io
from PIL import Image, ImageDraw, ImageFont
from flask import Response, session


class CaptchaGenerator:
    """验证码生成器类"""
    
    @staticmethod
    def generate_text(length=4):
        """
        生成验证码文本
        
        Args:
            length: 验证码长度，默认4位
            
        Returns:
            str: 验证码文本
        """
        captcha_text = ''.join(random.choice(string.digits + string.ascii_letters) for _ in range(length))
        session['captcha'] = captcha_text
        print(f"[验证码] 生成验证码: {captcha_text}")
        return captcha_text
    
    @staticmethod
    def generate_image(captcha_text, width=120, height=40):
        """
        生成验证码图片
        
        Args:
            captcha_text: 验证码文本
            width: 图片宽度，默认120
            height: 图片高度，默认40
            
        Returns:
            Response: Flask响应对象，包含PNG图片数据
        """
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
    
    @staticmethod
    def verify_captcha(input_captcha):
        """
        验证用户输入的验证码
        
        Args:
            input_captcha: 用户输入的验证码
            
        Returns:
            bool: 验证是否通过
        """
        if 'captcha' not in session:
            return False
        return input_captcha.upper() == session['captcha'].upper()
