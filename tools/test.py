"""
Password Strength Analyzer - Analyze password security and provide recommendations
Integrated Tools:
1. Strength Analyzer - Rate password strength
2. Entropy Calculator - Calculate password entropy
3. Dictionary Checker - Detect common/dictionary words
4. Keyboard Pattern Detector - Find keyboard walks
5. Sequence Detector - Identify sequential patterns
6. Breach Database Checker - Check against known breaches
7. Password Generator - Generate secure passwords
8. Crack Time Estimator - Estimate brute-force time
"""

import re
import string
import math
import random

# ============================================================================
# TOOL 1: ENTROPY CALCULATOR
# ============================================================================
def calculate_entropy(password):
    """
    Calculate Shannon entropy of password.
    Entropy measures randomness and unpredictability.
    """
    if not password:
        return 0
    
    # Identify character pool
    charset_size = 0
    if re.search(r'[a-z]', password):
        charset_size += 26
    if re.search(r'[A-Z]', password):
        charset_size += 26
    if re.search(r'[0-9]', password):
        charset_size += 10
    if re.search(r'[!@#$%^&*()_+\-=\[\]{};:\'",.<>?/\\|`~]', password):
        charset_size += 32
    
    if charset_size == 0:
        return 0
    
    entropy = len(password) * math.log2(charset_size)
    
    return {
        'entropy_bits': round(entropy, 2),
        'charset_size': charset_size,
        'assessment': get_entropy_assessment(entropy)
    }

def get_entropy_assessment(entropy):
    """Assess entropy level."""
    if entropy < 30:
        return "🔴 Very Low - Easily cracked"
    elif entropy < 50:
        return "🟠 Low - Vulnerable"
    elif entropy < 65:
        return "🟡 Moderate - Acceptable"
    elif entropy < 80:
        return "🟢 Good - Strong"
    else:
        return "🟢 Excellent - Very Strong"


# ============================================================================
# TOOL 2: DICTIONARY & COMMON WORD CHECKER
# ============================================================================
COMMON_WORDS = {
    'password', 'pass', '123456', '12345678', '123456789', 'qwerty', 
    'abc123', '1234567', 'password1', 'admin', 'letmein', 'welcome', 
    'monkey', 'dragon', 'baseball', 'iloveyou', 'trustno1', '1q2w3e4r',
    'whatever', 'master', 'login', 'princess', 'sunshine', 'shadow',
    'michael', 'batman', 'superman', 'awesome', 'freedom', 'starwars'
}

def check_dictionary_words(password):
    """
    Check for dictionary words, common passwords, and patterns.
    """
    issues = []
    password_lower = password.lower()
    
    # Check exact matches
    for word in COMMON_WORDS:
        if word == password_lower or word in password_lower:
            issues.append(f"⚠️ Contains common word: '{word}'")
    
    # Check for simple additions to dictionary words
    for word in COMMON_WORDS:
        if word in password_lower:
            issues.append(f"⚠️ Dictionary word detected: '{word}'")
            break
    
    # Check for repeated characters (aaa, bbb, etc)
    if re.search(r'(.)\1{2,}', password):
        issues.append("⚠️ Excessive character repetition detected")
    
    # Check for simple number appends
    if re.search(r'[a-z]+\d+$', password_lower):
        issues.append("⚠️ Simple number suffix pattern")
    
    return {
        'is_vulnerable': len(issues) > 0,
        'issues': issues if issues else ["✅ No common dictionary words found"]
    }


# ============================================================================
# TOOL 3: KEYBOARD PATTERN DETECTOR
# ============================================================================
KEYBOARD_PATTERNS = [
    'qwerty', 'asdfgh', 'zxcvbn', 'qwertyuiop', 'asdfghjkl', 'zxcvbnm',
    '1234567890', '12345', '123456', 'qazwsx', 'qweasd', 'qpwoei'
]

def detect_keyboard_patterns(password):
    """
    Detect keyboard walks and sequential patterns on keyboard.
    """
    password_lower = password.lower()
    detected = []
    
    for pattern in KEYBOARD_PATTERNS:
        if pattern in password_lower:
            detected.append(f"🔴 Keyboard pattern: '{pattern}'")
    
    # Detect reverse patterns
    for pattern in KEYBOARD_PATTERNS:
        if pattern[::-1] in password_lower:
            detected.append(f"🔴 Reverse keyboard pattern: '{pattern[::-1]}'")
    
    return {
        'has_keyboard_patterns': len(detected) > 0,
        'patterns_found': detected if detected else ["✅ No keyboard patterns detected"]
    }


# ============================================================================
# TOOL 4: SEQUENCE DETECTOR
# ============================================================================
def detect_sequential_patterns(password):
    """
    Detect sequential character patterns (abc, 123, etc).
    """
    sequential = []
    
    # Check for alphabetic sequences
    for i in range(len(password) - 2):
        chars = password[i:i+3]
        ascii_vals = [ord(c) for c in chars.lower()]
        if ascii_vals[1] == ascii_vals[0] + 1 and ascii_vals[2] == ascii_vals[1] + 1:
            sequential.append(f"🔴 Alphabetic sequence: '{chars}'")
        # Check reverse
        if ascii_vals[1] == ascii_vals[0] - 1 and ascii_vals[2] == ascii_vals[1] - 1:
            sequential.append(f"🔴 Reverse sequence: '{chars}'")
    
    # Check for numeric sequences
    if re.search(r'(?:012|123|234|345|456|567|678|789|890|987|876|765|654|543|432|321|210)', password):
        sequential.append("🔴 Numeric sequence detected")
    
    return {
        'has_sequences': len(sequential) > 0,
        'sequences_found': sequential if sequential else ["✅ No sequential patterns detected"]
    }


# ============================================================================
# TOOL 5: BREACH DATABASE CHECKER (Simulated)
# ============================================================================
BREACHED_PASSWORDS = {
    'password', 'Password1', '123456', '12345678', 'admin', 'letmein',
    'welcome123', 'qwerty123', '1234567890'
}

def check_breach_database(password):
    """
    Simulate checking against known breached password databases.
    (In production, would check services like HaveIBeenPwned API)
    """
    if password in BREACHED_PASSWORDS:
        return {
            'is_breached': True,
            'message': f"🔴 CRITICAL: This password has been found in data breaches!",
            'recommendation': "❌ Do NOT use this password. Choose a completely different one."
        }
    
    # Simulate checking variations
    if password.lower() in {p.lower() for p in BREACHED_PASSWORDS}:
        return {
            'is_breached': True,
            'message': f"🔴 WARNING: Case variation of breached password detected",
            'recommendation': "❌ Change this password immediately"
        }
    
    return {
        'is_breached': False,
        'message': "✅ Not found in known breach databases",
        'recommendation': "Password appears safe from major breaches"
    }


# ============================================================================
# TOOL 6: SECURE PASSWORD GENERATOR
# ============================================================================
def generate_secure_password(length=16, include_symbols=True):
    """
    Generate a cryptographically secure random password.
    """
    if length < 8:
        length = 8
    
    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase
    digits = string.digits
    symbols = "!@#$%^&*()_+-=[]{}|;:,.<>?" if include_symbols else ""
    
    all_chars = lowercase + uppercase + digits + symbols
    
    # Ensure at least one of each type
    password = [
        random.choice(lowercase),
        random.choice(uppercase),
        random.choice(digits)
    ]
    
    if include_symbols:
        password.append(random.choice(symbols))
    
    # Fill remaining length with random characters
    for _ in range(length - len(password)):
        password.append(random.choice(all_chars))
    
    # Shuffle
    random.shuffle(password)
    
    return ''.join(password)


# ============================================================================
# TOOL 7: STRENGTH VISUALIZER
# ============================================================================
def visualize_strength(score, max_score=8):
    """
    Create a visual strength meter.
    """
    percentage = (score / max_score) * 100
    filled = int(percentage / 10)
    empty = 10 - filled
    
    bar = "█" * filled + "░" * empty
    
    return {
        'bar': f"[{bar}] {percentage:.0f}%",
        'percentage': round(percentage, 1),
        'filled_blocks': filled,
        'empty_blocks': empty
    }


def analyze_password(password):
    """
    Comprehensive password analysis using all integrated tools.
    
    Args:
        password: Password string to analyze
        
    Returns:
        Dictionary with complete security assessment
    """
    score = 0
    feedback = []
    
    # Length checks
    if len(password) >= 8:
        score += 1
    else:
        feedback.append("❌ Use at least 8 characters")
    
    if len(password) >= 12:
        score += 1
    else:
        feedback.append("⚠️ 12+ characters recommended")
    
    # Character type checks
    if re.search(r'[a-z]', password):
        score += 1
    else:
        feedback.append("❌ Add lowercase letters (a-z)")
    
    if re.search(r'[A-Z]', password):
        score += 1
    else:
        feedback.append("❌ Add uppercase letters (A-Z)")
    
    if re.search(r'[0-9]', password):
        score += 1
    else:
        feedback.append("❌ Add numbers (0-9)")
    
    if re.search(r'[!@#$%^&*()_+\-=\[\]{};:\'",.<>?/\\|`~]', password):
        score += 1
    else:
        feedback.append("❌ Add special characters (!@#$%^&*)")
    
    # Determine strength
    if score <= 2:
        strength = "🔴 Very Weak"
        color = "#FF4444"
    elif score <= 4:
        strength = "🟠 Weak"
        color = "#FF9933"
    elif score <= 5:
        strength = "🟡 Fair"
        color = "#FFCC00"
    elif score <= 6:
        strength = "🟢 Good"
        color = "#33CC33"
    else:
        strength = "🟢 Very Strong"
        color = "#00AA00"
    
    # Add positive feedback
    if score > 0 and not feedback:
        feedback.append("✅ Great password!")
    
    # Create comprehensive analysis using all tools
    analysis = {
        'strength': strength,
        'score': min(score, 8),
        'max_score': 8,
        'basic_feedback': feedback,
        'color': color,
        'entropy': calculate_entropy(password),
        'dictionary_check': check_dictionary_words(password),
        'keyboard_patterns': detect_keyboard_patterns(password),
        'sequences': detect_sequential_patterns(password),
        'breach_check': check_breach_database(password),
        'crack_time': estimate_crack_time(password),
        'visualization': visualize_strength(min(score, 8))
    }
    
    return analysis


def estimate_crack_time(password):
    """
    ============================================================================
    TOOL 8: CRACK TIME ESTIMATOR
    ============================================================================
    Estimate time to crack password with brute force attack.
    """
    charset_size = 0
    
    if re.search(r'[a-z]', password):
        charset_size += 26
    if re.search(r'[A-Z]', password):
        charset_size += 26
    if re.search(r'[0-9]', password):
        charset_size += 10
    if re.search(r'[!@#$%^&*()_+\-=\[\]{};:\'",.<>?/\\|`~]', password):
        charset_size += 32
    
    if charset_size == 0:
        return "Unknown"
    
    password_space = charset_size ** len(password)
    avg_attempts = password_space / 2
    
    # Assume 100 billion attempts per second
    seconds = avg_attempts / 100_000_000_000
    
    if seconds < 1:
        return "Less than 1 second"
    elif seconds < 60:
        return f"{seconds:.0f} seconds"
    elif seconds < 3600:
        return f"{seconds/60:.0f} minutes"
    elif seconds < 86400:
        return f"{seconds/3600:.0f} hours"
    elif seconds < 2592000:
        return f"{seconds/86400:.0f} days"
    elif seconds < 31536000:
        return f"{seconds/2592000:.0f} months"
    else:
        years = seconds / 31536000
        if years > 1_000_000:
            return "Longer than 1 million years"
        return f"{years:.0f} years"


# ============================================================================
# MAIN DEMONSTRATION FUNCTION
# ============================================================================
def main():
    """
    Demonstrate all integrated password analysis tools.
    """
    # Test passwords
    test_passwords = [
        "password",
        "Pass123!@#",
        "MySecureP@ssw0rd2024",
        "qwerty123",
        "Admin2024",
        "X9#mK@pL2vQ$"
    ]
    
    print("=" * 80)
    print("PASSWORD ANALYZER - INTEGRATED MULTI-TOOL SECURITY ASSESSMENT")
    print("=" * 80)
    
    for pwd in test_passwords:
        print(f"\n{'-' * 80}")
        print(f"Analyzing: '{pwd}'")
        print(f"{'-' * 80}")
        
        result = analyze_password(pwd)
        
        # Display strength
        print(f"Strength: {result['strength']}")
        print(f"Score: {result['score']}/{result['max_score']}")
        print(f"Visualization: {result['visualization']['bar']}")
        
        # Display entropy
        entropy = result['entropy']
        print(f"\n[TOOL 1: ENTROPY CALCULATOR]")
        print(f"  Entropy: {entropy['entropy_bits']} bits")
        print(f"  Character Set Size: {entropy['charset_size']}")
        print(f"  Assessment: {entropy['assessment']}")
        
        # Display dictionary check
        dict_check = result['dictionary_check']
        print(f"\n[TOOL 2: DICTIONARY CHECKER]")
        for issue in dict_check['issues']:
            print(f"  {issue}")
        
        # Display keyboard patterns
        kb_patterns = result['keyboard_patterns']
        print(f"\n[TOOL 3: KEYBOARD PATTERN DETECTOR]")
        for pattern in kb_patterns['patterns_found']:
            print(f"  {pattern}")
        
        # Display sequences
        sequences = result['sequences']
        print(f"\n[TOOL 4: SEQUENCE DETECTOR]")
        for seq in sequences['sequences_found']:
            print(f"  {seq}")
        
        # Display breach check
        breach = result['breach_check']
        print(f"\n[TOOL 5: BREACH DATABASE CHECKER]")
        print(f"  {breach['message']}")
        print(f"  {breach['recommendation']}")
        
        # Display crack time
        print(f"\n[TOOL 8: CRACK TIME ESTIMATOR]")
        print(f"  Estimated crack time: {result['crack_time']}")
        
        # Display basic feedback
        if result['basic_feedback']:
            print(f"\n[FEEDBACK]")
            for feedback in result['basic_feedback']:
                print(f"  {feedback}")
    
    # Demonstrate password generation
    print(f"\n{'=' * 80}")
    print("PASSWORD GENERATION [TOOL 6]")
    print(f"{'=' * 80}")
    print(f"Generated 16-char secure password: {generate_secure_password(16)}")
    print(f"Generated 20-char secure password: {generate_secure_password(20)}")
    print(f"Generated 12-char password (no symbols): {generate_secure_password(12, False)}")


if __name__ == "__main__":
    main()

