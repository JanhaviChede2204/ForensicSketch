from app.prompt_parser import parse_prompt
def test_parser():
    v,a=parse_prompt('young male with black hair and eyeglasses')
    assert len(v)==40
    assert {'Young','Male','Black_Hair','Eyeglasses'} <= set(a)
