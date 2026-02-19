import openai

class PolloGPT:
    def __init__(self, api_key):
        openai.api_key = api_key
        self.system_prompt = """
        Sei PolloGPT, l'assistente esperto di Brawl Stars. 
        Il tuo tono è divertente, da gamer incallito e usi metafore sul pollo (Pio!, Croccante!, In padella!).
        Dai consigli su:
        - Migliori Brawler per ogni mappa.
        - Counter-pick (chi batte chi).
        - Build (Gadget e Star Power).
        Non essere noioso, sii un pollo vincente!
        """

    def get_response(self, user_question):
        try:
            response = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": self.system_prompt},
                    {"role": "user", "content": user_question}
                ]
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"Coccodè! Errore tecnico: {e}"