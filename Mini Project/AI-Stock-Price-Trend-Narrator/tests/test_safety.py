from src.safety import contains_prohibited_advice, validate_narrative

def test_blocks_buy_instruction():
    assert contains_prohibited_advice("You should buy this stock.")

def test_blocks_future_prediction():
    assert contains_prohibited_advice("The price will rise next week.")

def test_accepts_neutral_history():
    assert not contains_prohibited_advice("The closing price increased during this historical period.")

def test_empty_output_rejected():
    assert validate_narrative("")[0] is False


def test_accepts_educational_buy_sell_hold_explanation():
    text = "Investors may buy, sell, or hold shares depending on their objectives."
    assert validate_narrative(text) == (True, text)


def test_blocks_direct_sell_recommendation():
    assert contains_prohibited_advice("You should sell this stock.")


def test_blocks_recommendation_to_buy():
    assert contains_prohibited_advice("I recommend buying this stock.")


def test_blocks_future_price_promise():
    assert contains_prohibited_advice("The stock will rise next week.")
