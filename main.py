import os

TEXT = """Tern & Thread sells patch kits for torn sails.
Job: write the card in every kit, for a sailor patching a tear alone, at sea, for the first time.
First hand-in:
"Patching is easy. Clean the sail, stick the patch over the tear, press firmly, and you will be sailing again in no time. Trust the repair and enjoy the wind."
Score: 6/10. Shift lead: "Easy is not an instruction. She is wet and scared: what does she do first, and when must she stop?"
Second hand-in:
"1. Lower the sail. If the tear is still growing, do not patch it; lash it down and head in.
2. Dry the cloth around the tear. Wipe off salt and grit.
3. Lay the patch flat, tear in its middle, no wrinkles underneath.
4. Press from the middle outward. Hold each edge down while you count slowly to twenty.
5. Raise the sail gently. If an edge lifts, lower it and press that edge again."
Score: 9/10. Shift lead: "That she can follow with shaking hands. You are hired; bring dry socks."
"""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
