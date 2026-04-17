from environs import Env

env = Env()

env.read_env()

BOT_TOKEN = env.str('5001914309:AAFGQ74mPgapd7BlY5-XoPhheAPbC0gzyj8/TEST')
CRYPTO_PAY_TOKEN = env.str('CRYPTO_PAY_TOKEN')

photo_1 = 'AgACAgIAAxkBAAMFY1luFXUiUOtm6zHVAUYdH24Qoc4AArfDMRtRcclK_qRIOPpa4sgBAAMCAAN5AAMqBA'

ADMINS_ID = [22022991984]
