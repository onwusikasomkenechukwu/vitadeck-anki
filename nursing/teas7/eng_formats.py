from ._cards import B, C, M

DECK = "ATI TEAS 7::4 English & Language Usage::Conventions of Standard English"

# Practice in the TEAS 7 alternate formats for English.
CARDS = [
    B("SELECT ALL THAT APPLY: Which sentences are punctuated correctly?<br>• The nurse checked the chart; then she called the doctor.<br>• The nurse checked the chart, then she called the doctor.<br>• After checking the chart, the nurse called the doctor.<br>• The nurse checked the chart and she called, the doctor.",
      "The first (semicolon) and third (comma after an introductory phrase).", "The second is a comma splice; the fourth has a misplaced comma.", "punctuation multiselect"),
    B("SELECT ALL THAT APPLY: Which words are spelled correctly?<br>• receive<br>• occassion<br>• necessary<br>• privilege<br>• calender",
      "receive; necessary; privilege.", "Correct spellings: occasion, calendar.", "spelling multiselect"),
    B("SELECT ALL THAT APPLY: Which are complete sentences?<br>• Although the clinic was busy.<br>• The clinic was busy.<br>• Running late again.<br>• She ran.",
      "'The clinic was busy.' and 'She ran.'", "The others are fragments (a dependent clause and a phrase with no subject or verb).", "sentences multiselect"),
]
