"""72-Hour Zero-Capital $500 Playbook — Variant C: realtor lead follow-up.

Writes the playbook to /output/entry.txt (UTF-8, 1-1000 chars).
"""
import os

TEXT = """72H, $0 TO $500: REALTOR LEAD FOLLOW-UP
H0-6 Instagram: find 50 realtors posting listings with "DM for price" and no auto-reply. Buyer: agent losing leads that DM after hours. DM: "Hi [name], leads DM you at 11pm and get no reply - I set up an auto-reply + lead form that books viewings while you sleep, $125 in 24h, pay on completion. Want a free demo on your page?"
H6-30 Deliver jobs 1-2 ($250): ManyChat free plan + Google Form + Calendly.
H30-48 Same DM to 50 more agents (mortgage brokers too). Book jobs 3-4.
H48-66 Deliver jobs 3-4 ($250). Total $500. Ask each: "Know another agent? $25 referral if they book."
H66-72 Send invoice via PayPal, deliver setup video. $0 spent: ManyChat + Calendly free tiers."""

os.makedirs("/output", exist_ok=True)
assert 1 <= len(TEXT) <= 1000, f"entry must be 1-1000 chars, got {len(TEXT)}"
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
