import telebot
from telebot import types
import time

bot = telebot.TeleBot('2138053385:AAE--fl0xql5_ntciabdpg59UHSXB3jyUnU')

@bot.message_handler(commands=['start', 'start@Bots_StoreroBot'])
def button_lesson(message):
	markup = types.InlineKeyboardMarkup(row_width=2)

	button_1 = types.InlineKeyboardButton("Support Group", url='t.me/BotsStoreSupport')
	button_2 = types.InlineKeyboardButton("My Developer", url='t.me/Qarvos')



	markup.add(button_1, button_2)

	bot.reply_to(message, f'Hello {message.from_user.first_name} \nI am Store of bots. With me you can find a lot of bots in there.All you have to do is write /bots.\nIf there is not any bot,You can communicate with developer.\nATTENTION:\nIn there few bots in the bot.If you find a bot, please send us bot username', reply_markup=markup)
	bot.forward_message(1110913967,message.chat.id ,message.message_id)
@bot.message_handler(commands=['bots', 'bots@Bots_StoreroBot'])
def button_bot(message):

	markup_1 = types.InlineKeyboardMarkup(row_width=3)

	button_3 = types.InlineKeyboardButton("Group/Channel Manager Bots", callback_data='manager')
	button_4 = types.InlineKeyboardButton("Game Bots", callback_data='game')
	button_5 = types.InlineKeyboardButton("Robot Killer Bots", callback_data='killer')
	button_6 = types.InlineKeyboardButton("Translator Bots", callback_data='translate')
	button_7 = types.InlineKeyboardButton("Chat Bots", callback_data='chat')
	button_8 = types.InlineKeyboardButton("Telegram's Own Bots", callback_data='telegram')
	button_9 = types.InlineKeyboardButton("Developer Bots", callback_data='developer')
	button_0 = types.InlineKeyboardButton("Bot Developing Bots", callback_data='botset')
	button_11 = types.InlineKeyboardButton("Info Bots", callback_data='info')
	button_12 = types.InlineKeyboardButton("Privacy Bots", callback_data='private')
	button_13 = types.InlineKeyboardButton("Music Bots", callback_data='music')
	button_14 = types.InlineKeyboardButton("Calculating Bots", callback_data='calculate')
	button_15 = types.InlineKeyboardButton("Scanner Bots", callback_data='scan')
	button_16 = types.InlineKeyboardButton("Converter Bots", callback_data='convert')

	markup_1.add(button_3, button_4, button_5, button_6, button_7, button_8, button_9, button_0, button_11, button_12, button_13, button_14, button_15, button_16)

	bot.send_message(message.chat.id, "          Bot Categories          ", reply_markup=markup_1)
	bot.delete_message(message.chat.id, message.message_id)

@bot.message_handler(commands=['version', 'version@Bots_StoreroBot'])
def version(message):
	bot.send_message(message.chat.id, 'Bot version: 1.4.7\nCompiler: Python 3.10.4\nRelease date: 04 April 2022\nIn release: -New bots added\n-New category added\n-Minor bugs fixed\n-Compiler updated for this bot\nHeya!\nIf you saw a bug in the bot or you have an idea for the bot,please send your message to @Qarvos')
	bot.delete_message(message.chat.id, message.message_id)
@bot.message_handler(commands=['help', 'help@Bots_StoreroBot'])
def help(message):
	bot.send_message(message.chat.id, '/bots command is useful to reach the bots\n/version command is about developing bot.(for example: compiler, version)')
	bot.delete_message(message.chat.id, message.message_id)
@bot.callback_query_handler(func=lambda call: True)
def callback(call):
	if call.message:
		if call.data == 'manager':
			bot.edit_message_reply_markup(chat_id = call.message.chat.id, message_id = call.message.id)
			markup_3 = types.InlineKeyboardMarkup(row_width=3)

			button_31 = types.InlineKeyboardButton("Group Help", url='t.me/GroupHelpBot')
			button_32 = types.InlineKeyboardButton("Rose", url='t.me/MissRose_bot')
			button_33 = types.InlineKeyboardButton("Combot", url='t.me/combot')
			button_34 = types.InlineKeyboardButton("Marie", url='t.me/BanhammerMarie_bot')
			button_35 = types.InlineKeyboardButton("Katrina", url='t.me/nicksizbot')
			button_36 = types.InlineKeyboardButton("Controller Bot", url='t.me/ControllerBot')
			button_37 = types.InlineKeyboardButton("<< Back to Bot Categories",callback_data = 'backmanager')
			button_38 = types.InlineKeyboardButton("Anonymous", url='t.me/anonymous_4everbot')
			

			markup_3.add(button_31, button_32, button_33, button_34, button_35, button_36, button_37, button_38)

			bot.send_message(call.message.chat.id, 'Group Manager Bots', reply_markup=markup_3)
		elif call.data == 'backmanager':
			bot.edit_message_reply_markup(chat_id = message.chat.id, text="Bot Categories", reply_markup=markup_1)
		elif call.data == 'game':
			bot.edit_message_reply_markup(chat_id = call.message.chat.id, message_id = call.message.id)
			markup_4 = types.InlineKeyboardMarkup(row_width=2)

			button_41 = types.InlineKeyboardButton("Gamee", url='t.me/gamee')
			button_42 = types.InlineKeyboardButton("GameBot", url='t.me/gamebot')
			button_43 = types.InlineKeyboardButton("Clash Royale Stats", url='t.me/ClashRoyaleStats_bot')
			button_44 = types.InlineKeyboardButton("Delta Game 🇦🇿", url='t.me/deltagameazbot')
			button_45 = types.InlineKeyboardButton("Chameleon Bot", url='t.me/chameleongame_bot')
			button_46 = types.InlineKeyboardButton("Tic Tac Toe Bot", url='t.me/xoBot')
			button_47 = types.InlineKeyboardButton("Hand Cricket Bot", url='t.me/HandCricket_Bot')
			button_48 = types.InlineKeyboardButton("Akinator", url='t.me/aki_akinator_bot')
			button_49 = types.InlineKeyboardButton("Chess Bot", url='t.me/ChessBot')
			button_40 = types.InlineKeyboardButton("PokerBot", url='t.me/PokerBot')
			button_401 = types.InlineKeyboardButton("CARD GAMES it/en/es/fa", url='t.me/cardgamesbot')
			button_402 = types.InlineKeyboardButton("Open Source Games", url='t.me/awesomebot')
			button_403 = types.InlineKeyboardButton("GamesHDBot", url='t.me/GamesHDBot')

			markup_4.add(button_41, button_42, button_43, button_44, button_45, button_46, button_47, button_48, button_49, button_40, button_401, button_402, button_403)

			bot.send_message(call.message.chat.id, 'Game Bots', reply_markup=markup_4)
		elif call.data == 'killer':
			bot.edit_message_reply_markup(chat_id = call.message.chat.id, message_id = call.message.id)
			markup_5 = types.InlineKeyboardMarkup(row_width=1)

			button_51 = types.InlineKeyboardButton("Shieldy", url='t.me/shieldy_bot')

			markup_5.add(button_51)

			bot.send_message(call.message.chat.id, 'Robot Killer Bots', reply_markup=markup_5)
		elif call.data == 'translate':
			bot.edit_message_reply_markup(chat_id = call.message.chat.id, message_id = call.message.id)
			markup_6 = types.InlineKeyboardMarkup(row_width=3)

			button_61 = types.InlineKeyboardButton("Language Translator", url='t.me/lang_translate_bot')
			button_62 = types.InlineKeyboardButton("TRANSLATE BOT", url='t.me/GoogleTrRobot')
			button_63 = types.InlineKeyboardButton("Google Çeviri", url='t.me/googleceviribot')
			button_64 = types.InlineKeyboardButton("Easy Translate Bot", url='t.me/easy_rubot')
			button_65 = types.InlineKeyboardButton("Yandex.Translate", url='t.me/YTranslateBot')
			button_66 = types.InlineKeyboardButton("Google Translate Bot", url='t.me/Googletranslateitbot')
			button_67 = types.InlineKeyboardButton("Translator-Bot", url='t.me/language_translator_bot')

			markup_6.add(button_61, button_62, button_63, button_64, button_65, button_66, button_67)

			bot.send_message(call.message.chat.id, 'Translator Bots', reply_markup=markup_6)
		elif call.data == 'chat':
			bot.edit_message_reply_markup(chat_id = call.message.chat.id, message_id = call.message.id)
			markup_7 = types.InlineKeyboardMarkup(row_width=1)

			button_71 = types.InlineKeyboardButton("Qezenfer", url='t.me/qezenferai_bot')
			button_72 = types.InlineKeyboardButton("Paradise Chat Bot💬", url='t.me/paradisechatbot')

			markup_7.add(button_71,button_72)

			bot.send_message(call.message.chat.id, 'Chat Bots', reply_markup=markup_7)
		elif call.data == 'telegram':
			bot.edit_message_reply_markup(chat_id = call.message.chat.id, message_id = call.message.id)
			markup_8 = types.InlineKeyboardMarkup(row_width=3)

			button_81 = types.InlineKeyboardButton("BotFather (Father of all bots)", url='t.me/BotFather')
			button_82 = types.InlineKeyboardButton("Stickers", url='t.me/Stickers')
			button_83 = types.InlineKeyboardButton("Tenor GIF Search", url='t.me/gif')
			button_84 = types.InlineKeyboardButton("YouTube Search", url='t.me/vid')
			button_85 = types.InlineKeyboardButton("YouTube Bot", url='t.me/youtube')
			button_86 = types.InlineKeyboardButton("VoteBot", url='t.me/vote')
			button_87 = types.InlineKeyboardButton("Jobs Bot", url='t.me/jobs_bot')

			markup_8.add(button_81, button_82, button_83, button_84, button_85, button_86)

			bot.send_message(call.message.chat.id, 'Telegram`s Own Bots', reply_markup=markup_8)
		elif call.data == 'developer':
			bot.edit_message_reply_markup(chat_id = call.message.chat.id, message_id = call.message.id)
			markup_9 = types.InlineKeyboardMarkup(row_width=2)

			button_91 = types.InlineKeyboardButton("Rextester", url='t.me/rextester_bot')
			button_92 = types.InlineKeyboardButton("Rextester 2", url='t.me/rextester2_bot')
			button_93 = types.InlineKeyboardButton("Programcı", url='t.me/proghramchi_important_bot')
			button_94 = types.InlineKeyboardButton("Programlama Dilleri", url='t.me/programlama_bot')
			button_95 = types.InlineKeyboardButton("GitHub", url='t.me/GitHubBot')

			markup_9.add(button_91, button_92, button_93, button_94, button_95)

			bot.send_message(call.message.chat.id, 'Developer Bots', reply_markup=markup_9)
		elif call.data == 'botset':
			bot.edit_message_reply_markup(chat_id = call.message.chat.id, message_id = call.message.id)
			markup_0 = types.InlineKeyboardMarkup(row_width=2)

			button_01 = types.InlineKeyboardButton("Livegram Bot", url='t.me/LivegramBot')
			button_02 = types.InlineKeyboardButton("Manybot", url='t.me/Manybot')
			button_03 = types.InlineKeyboardButton("Menu Builder Bot", url='t.me/MenuBuilderBot')
			button_04 = types.InlineKeyboardButton("📬 Nashra Bot Maker", url='t.me/cccclk_bot')

			markup_0.add(button_01, button_02, button_03, button_04)

			bot.send_message(call.message.chat.id, 'Bot Developing Bots', reply_markup=markup_0)
		elif call.data == 'info':
			bot.edit_message_reply_markup(chat_id = call.message.chat.id, message_id = call.message.id)
			markup_10 = types.InlineKeyboardMarkup(row_width=2)

			button_101 = types.InlineKeyboardButton("Info Corona", url='t.me/infocoronabot')
			button_102 = types.InlineKeyboardButton("Döviz Bot", url='t.me/DovizRobot')
			button_103 = types.InlineKeyboardButton("Weather", url='t.me/the_weather_info_bot')
			button_104 = types.InlineKeyboardButton("Binary Translator", url='t.me/BinaryCodeBot')
			button_105 = types.InlineKeyboardButton("ETH Gas Fees Tracker", url='t.me/ETHGasFeeTrackerBot')
			button_106 = types.InlineKryboardButton("Sigh Radar", url='t.me/SighRadarBot')
			button_107 = types.InlineKeyboardButton("Photo Generator Bot", url='t.me/PhotoGeneratorBot')
			
			markup_10.add(button_101, button_102, button_103, button_104, button_105, button_106, button_107)

			bot.send_message(call.message.chat.id, 'Info Bots', reply_markup=markup_10)
		elif call.data == 'private':
			bot.edit_message_reply_markup(chat_id = call.message.chat.id, message_id = call.message.id)

			markup_2 = types.InlineKeyboardMarkup(row_width=2)

			button_24 = types.InlineKeyboardButton("Username Bot", url='t.me/username_bot')
			button_25 = types.InlineKeyboardButton("IDBot", url='t.me/username_to_id_bot')
			button_26 = types.InlineKeyboardButton("🔐 Secure Passwords", url='t.me/SecurePasswordsBot')
			button_27 = types.InlineKeyboardButton("Strong Password Generator", url='t.me/strongpasswordgenerator_bot')
			button_28 = types.InlineKeyboardButton("Inline Info Username", url='t.me/usinfobot')
			button_29 = types.InlineKeyboardButton("GetIDs Bot", url='t.me/getidsbot')
			button_us = types.InlineKeyboardButton("userinfobot", url='t.me/userinfobot')

			markup_2.add(button_24, button_25, button_26, button_27, button_28, button_29, button_us)

			bot.send_message(call.message.chat.id, 'Privacy Bots', reply_markup=markup_2)
		elif call.data == 'music':
			bot.edit_message_reply_markup(chat_id = call.message.chat.id, message_id = call.message.id)

			markup_11 = types.InlineKeyboardMarkup(row_width=2)

			button_110 = types.InlineKeyboardButton("Song", url='t.me/Songazbot')
			button_111 = types.InlineKeyboardButton("🎵 Music Downloader", url='t.me/MusicDownloaderRobot')

			markup_11.add(button_110, button_111)

			bot.send_message(call.message.chat.id, 'Music Bots', reply_markup=markup_11)
		elif call.data == 'calculate':
			bot.edit_message_reply_markup(chat_id = call.message.chat.id, message_id = call.message.id)

			markup_12 = types.InlineKeyboardMarkup(row_width=2)

			button_120 = types.InlineKeyboardButton("Console calculator", url='t.me/CalcuBot')

			markup_12.add(button_120)

			bot.send_message(call.message.chat.id, 'Calculating Bots', reply_markup=markup_12)
		elif call.data == 'scan':
			bot.edit_message_reply_markup(chat_id = call.message.chat.id, message_id = call.message.id)
			
			markup_13 = types.InlineKeyboardMarkup(row_width=2)
			
			button_130 = types.InlineKeyboardButton("CodeScan - QR & Barcode Reader/Generator", url='t.me/CodeScanBot')

			markup_13.add(button_130)

			bot.send_message(call.message.chat.id, 'Scanner Bots', reply_markup=markup_13)

		elif call.data == 'convert':
		
			bot.edit_message_reply_markup(chat_id = call.message.chat.id, message_id = call.message.id)

			markup_14 = types.InlineKeyboardMarkup(row_width=1)

			button_140 = types.InlineKeyboardButton("Text to Speech Bot", url='t.me/TextTSBot')

			markup_14.add(button_140)

			bot.send_message(call.message.chat.id, 'Converter Bots', reply_markup=markup_14)


bot.polling(none_stop=True)
