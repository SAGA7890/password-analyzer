"""
Interactive Password Analyzer - Get user input and analyze passwords
"""

from tools.password_analyzer import analyze_password

def main():
    print("\n" + "=" * 80)
    print("PASSWORD ANALYZER - INTERACTIVE MODE")
    print("=" * 80)
    
    while True:
        print("\nOptions:")
        print("1. Analyze a password")
        print("2. Exit")
        
        choice = input("\nEnter choice (1 or 2): ").strip()
        
        if choice == "2":
            print("Goodbye!")
            break
        
        if choice == "1":
            pwd = input("\nEnter password to analyze: ").strip()
            
            if not pwd:
                print("❌ Password cannot be empty!")
                continue
            
            print("\nAnalyzing...")
            result = analyze_password(pwd)
            
            # Display results
            print(f"\n{'-' * 80}")
            print(f"Password Strength Analysis for: '{pwd[:10]}{'...' if len(pwd) > 10 else ''}'")
            print(f"{'-' * 80}")
            
            print(f"\nStrength: {result['strength']}")
            print(f"Score: {result['score']}/{result['max_score']}")
            print(f"Visualization: {result['visualization']['bar']}")
            
            # Entropy
            entropy = result['entropy']
            print(f"\n[ENTROPY] {entropy['entropy_bits']} bits - {entropy['assessment']}")
            
            # Dictionary check
            dict_check = result['dictionary_check']
            if dict_check['is_vulnerable']:
                print(f"[DICTIONARY] ⚠️ Vulnerable - Contains common words")
            else:
                print(f"[DICTIONARY] ✅ Safe - No common dictionary words")
            
            # Keyboard patterns
            kb = result['keyboard_patterns']
            if kb['has_keyboard_patterns']:
                print(f"[KEYBOARD] 🔴 Detected keyboard pattern walks")
            else:
                print(f"[KEYBOARD] ✅ No keyboard patterns")
            
            # Sequences
            seq = result['sequences']
            if seq['has_sequences']:
                print(f"[SEQUENCES] 🔴 Contains sequential patterns")
            else:
                print(f"[SEQUENCES] ✅ No sequential patterns")
            
            # Breach check
            breach = result['breach_check']
            print(f"\n[BREACH CHECK]")
            print(f"  {breach['message']}")
            
            # Crack time
            print(f"\n[CRACK TIME] {result['crack_time']}")
            
            # Feedback
            if result['basic_feedback']:
                print(f"\n[RECOMMENDATIONS]")
                for feedback in result['basic_feedback']:
                    print(f"  {feedback}")
            
        else:
            print("❌ Invalid choice! Enter 1 or 2.")

if __name__ == "__main__":
    main()
