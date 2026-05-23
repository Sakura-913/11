"""
数据导出模块
提供Excel和CSV格式数据导出功能
"""
import csv
import io
from datetime import datetime
from flask import Response
from urllib.parse import quote


class DataExporter:
    """数据导出器类"""
    
    @staticmethod
    def export_to_csv(data, filename, headers=None):
        """
        导出数据为CSV格式
        
        Args:
            data: 要导出的数据列表（字典列表）
            filename: 文件名（不含扩展名）
            headers: 表头列表，如果为None则使用数据的键
            
        Returns:
            Response: Flask响应对象，包含CSV文件数据
        """
        if not data:
            return Response("无数据可导出", status=400)
        
        output = io.StringIO()
        
        if headers is None:
            headers = list(data[0].keys())
        
        writer = csv.DictWriter(output, fieldnames=headers)
        writer.writeheader()
        writer.writerows(data)
        
        output.seek(0)
        
        encoded_filename = quote(f'{filename}_{datetime.now().strftime("%Y%m%d_%H%M%S")}.csv')
        
        response = Response(
            output.getvalue(),
            mimetype='text/csv',
            headers={
                'Content-Disposition': f"attachment; filename*=UTF-8''{encoded_filename}"
            }
        )
        
        return response
    
    @staticmethod
    def export_to_excel(data, filename, headers=None):
        """
        导出数据为Excel格式
        注意：需要安装openpyxl库
        
        Args:
            data: 要导出的数据列表（字典列表）
            filename: 文件名（不含扩展名）
            headers: 表头列表，如果为None则使用数据的键
            
        Returns:
            Response: Flask响应对象，包含Excel文件数据
        """
        try:
            from openpyxl import Workbook
            from openpyxl.styles import Font, Alignment
        except ImportError:
            print("[警告] openpyxl库未安装，请运行: pip install openpyxl")
            return Response("Excel导出功能需要安装openpyxl库", status=400)
        
        if not data:
            return Response("无数据可导出", status=400)
        
        wb = Workbook()
        ws = wb.active
        ws.title = "数据导出"
        
        if headers is None:
            headers = list(data[0].keys())
        
        header_font = Font(bold=True, size=12)
        header_alignment = Alignment(horizontal='center', vertical='center')
        
        for col, header in enumerate(headers, 1):
            cell = ws.cell(row=1, column=col, value=header)
            cell.font = header_font
            cell.alignment = header_alignment
        
        for row_idx, row_data in enumerate(data, 2):
            for col_idx, header in enumerate(headers, 1):
                value = row_data.get(header, '')
                ws.cell(row=row_idx, column=col_idx, value=value)
        
        for col in ws.columns:
            max_length = 0
            column = col[0].column_letter
            for cell in col:
                try:
                    if len(str(cell.value)) > max_length:
                        max_length = len(str(cell.value))
                except:
                    pass
            adjusted_width = (max_length + 2) * 1.2
            ws.column_dimensions[column].width = adjusted_width
        
        output = io.BytesIO()
        wb.save(output)
        output.seek(0)
        
        from urllib.parse import quote
        encoded_filename = quote(f'{filename}_{datetime.now().strftime("%Y%m%d_%H%M%S")}.xlsx')
        
        response = Response(
            output.getvalue(),
            mimetype='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
            headers={
                'Content-Disposition': f"attachment; filename*=UTF-8''{encoded_filename}"
            }
        )
        
        return response
