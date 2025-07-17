import re
from typing import Dict, List

def validate_password(password: str) -> Dict[str, any]:
    """
    パスワード強度をチェック
    
    Args:
        password (str): 検証するパスワード
        
    Returns:
        Dict: {
            'valid': bool,
            'errors': List[str],
            'strength': str
        }
    """
    errors = []
    
    # 最小長チェック
    if len(password) < 8:
        errors.append("Password must be at least 8 characters long")
    
    # 最大長チェック
    if len(password) > 128:
        errors.append("Password must be less than 128 characters")
    
    # 大文字チェック
    if not re.search(r'[A-Z]', password):
        errors.append("Password must contain at least one uppercase letter")
    
    # 小文字チェック
    if not re.search(r'[a-z]', password):
        errors.append("Password must contain at least one lowercase letter")
    
    # 数字チェック
    if not re.search(r'\d', password):
        errors.append("Password must contain at least one number")
    
    # 特殊文字チェック
    if not re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
        errors.append("Password must contain at least one special character")
    
    # 強度判定
    strength = "weak"
    if len(errors) == 0:
        if len(password) >= 12:
            strength = "strong"
        else:
            strength = "medium"
    
    return {
        'valid': len(errors) == 0,
        'errors': errors,
        'strength': strength
    }

def validate_email(email: str) -> Dict[str, any]:
    """
    メールアドレス形式をチェック
    
    Args:
        email (str): 検証するメールアドレス
        
    Returns:
        Dict: {
            'valid': bool,
            'errors': List[str]
        }
    """
    errors = []
    
    # 基本的な形式チェック
    email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    if not re.match(email_pattern, email):
        errors.append("Invalid email format")
        return {'valid': False, 'errors': errors}
    
    # 長さチェック
    if len(email) > 120:
        errors.append("Email must be less than 120 characters")
    
    # ローカル部分チェック（@より前）
    local_part = email.split('@')[0]
    if len(local_part) > 64:
        errors.append("Email local part must be less than 64 characters")
    
    # 禁止された文字チェック
    if '..' in email:
        errors.append("Email cannot contain consecutive dots")
    
    if email.startswith('.') or email.endswith('.'):
        errors.append("Email cannot start or end with a dot")
    
    return {
        'valid': len(errors) == 0,
        'errors': errors
    }

def validate_username(username: str) -> Dict[str, any]:
    """
    ユーザー名をチェック
    
    Args:
        username (str): 検証するユーザー名
        
    Returns:
        Dict: {
            'valid': bool,
            'errors': List[str]
        }
    """
    errors = []
    
    # 長さチェック
    if len(username) < 3:
        errors.append("Username must be at least 3 characters long")
    
    if len(username) > 20:
        errors.append("Username must be less than 20 characters")
    
    # 文字種チェック（英数字・アンダースコア・ハイフンのみ）
    if not re.match(r'^[a-zA-Z0-9_-]+$', username):
        errors.append("Username can only contain letters, numbers, underscores, and hyphens")
    
    # 開始文字チェック（英字または数字で開始）
    if not re.match(r'^[a-zA-Z0-9]', username):
        errors.append("Username must start with a letter or number")
    
    # 終了文字チェック（英字または数字で終了）
    if not re.match(r'.*[a-zA-Z0-9]$', username):
        errors.append("Username must end with a letter or number")
    
    # 予約語チェック
    reserved_words = ['admin', 'root', 'api', 'www', 'mail', 'ftp', 'localhost', 'test']
    if username.lower() in reserved_words:
        errors.append("This username is reserved and cannot be used")
    
    return {
        'valid': len(errors) == 0,
        'errors': errors
    }

def validate_signup_data(data: Dict) -> Dict[str, any]:
    """
    サインアップデータ全体をバリデーション
    
    Args:
        data (Dict): サインアップデータ
        
    Returns:
        Dict: {
            'valid': bool,
            'field_errors': Dict[str, List[str]],
            'general_errors': List[str]
        }
    """
    field_errors = {}
    general_errors = []
    
    # 必須フィールドチェック
    required_fields = ['username', 'email', 'password']
    for field in required_fields:
        if not data.get(field):
            field_errors[field] = [f"{field.capitalize()} is required"]
    
    # 各フィールドのバリデーション
    if data.get('username'):
        username_result = validate_username(data['username'])
        if not username_result['valid']:
            field_errors['username'] = username_result['errors']
    
    if data.get('email'):
        email_result = validate_email(data['email'])
        if not email_result['valid']:
            field_errors['email'] = email_result['errors']
    
    if data.get('password'):
        password_result = validate_password(data['password'])
        if not password_result['valid']:
            field_errors['password'] = password_result['errors']
    
    return {
        'valid': len(field_errors) == 0 and len(general_errors) == 0,
        'field_errors': field_errors,
        'general_errors': general_errors
    }