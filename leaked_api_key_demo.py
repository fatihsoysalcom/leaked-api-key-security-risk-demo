import os
import time

# Simulate a scenario where an employee leaves the company.
# Their API key, which was previously used for accessing a service,
# is not properly revoked.

# In a real-world scenario, this would be a sensitive API key.
# For demonstration, we use a placeholder.
EMPLOYEE_API_KEY = os.environ.get("EMPLOYEE_API_KEY", "sk_test_abcdef1234567890")

# Simulate a service that uses the API key.
class SensitiveService:
    def __init__(self, api_key):
        self.api_key = api_key
        print(f"[Service] Initialized with API Key: {self.api_key[:5]}...{self.api_key[-5:]}")

    def access_data(self, resource):
        # In a real service, this would involve authentication and authorization.
        # Here, we just check if the key is valid (simulated).
        if self.api_key == EMPLOYEE_API_KEY:
            print(f"[Service] Access granted to resource '{resource}' using valid key.")
            return {"data": f"Sensitive data for {resource}"}
        else:
            print(f"[Service] Access denied. Invalid API Key.")
            return None

# --- Simulation Start ---

print("--- Simulating Employee Offboarding ---")

# Scenario 1: Employee's account is deactivated, but API key remains active.
print("\n--- Scenario 1: Employee leaves, API key still active ---")

# The employee's account in the authentication system is deactivated.
# However, the API key they used is still valid for the service.

# Simulate the service still being operational and accessible with the old key.
sensitive_service = SensitiveService(EMPLOYEE_API_KEY)

# An attacker (or another rogue process) might find or have access to this key.
# Let's simulate an unauthorized access attempt.
print("\n[Attacker] Attempting to access sensitive data using the leaked key...")
accessed_data = sensitive_service.access_data("customer_records")

if accessed_data:
    print(f"[Attacker] Successfully accessed: {accessed_data}")
else:
    print("[Attacker] Failed to access data.")

# This demonstrates that even if the user account is gone, the API key can still grant access.

print("\n--- Simulation End ---")
print("Key takeaway: API keys must be revoked along with user accounts during offboarding.")
