story = {

    "start": {
        "speaker": "ฮาร์ท",
        "text": "หู้อ้วน ทาสเราฝากเอาดอกไม้มาให้บันนี่นนท์",
        "side": "left",

        "left_sprite": "heart_hdg.png",
        "right_sprite": "tofu_annoy.png",

        "choices": [
            ("เถียงกลับ", "argue"),
            ("งอน", "sad")
        ]
    },

    "argue": {
        "speaker": "เต้าหู้",
        "text": "แกนั่นแหละอ้วน เดี๋ยวชั้นเอาดอกไม้ไปให้บันนี่นนท์ให้",
        "side": "right",

        "left_sprite": "heart_shock.png",
        "right_sprite": "tofu_angry.png",

        "choices": [
            ("เอาดอกไม้ไปให้บันนี่นนท์", "flower")
        ]
    },

    "flower": {
        "speaker": "เต้าหู้",
        "text": "ไก่โต้งฝากมาให้ แถมไอแมววัวนั่นบอกว่าฉันอ้วนอีก",
        "side": "left",

        "speaker": "บันนี่นนท์",
        "text": "หู้แค่ขนฟู !",
        "side": "left",

        "left_sprite": "bunnynon.png",
        "right_sprite": "tofu_smile.png",

        "choices": [
            ("เบ้บตด", "fart")
        ]
    },

    "fart": {
        "speaker": "บันนี่นนท์",
        "text": "เบ้บตด ตด ๆ ปู้ด ๆ",
        "side": "right",

        "speaker": "ไก่โต้ง",
        "text": "เบ้บนั่นแหละ",
        "side": "right",       

        "left_sprite": "bunnynon_treat.png",
        "right_sprite": "kaitong_angry.png",

        

        "choices": [
            ("เค้าตดก็ได้", "love"),
            ("เบ้บนั่นแหละ บู้ ๆๆๆๆ","ngon")
        ]
    },
    "ngon": {
        "speaker": "ไก่โต้ง",
        "text": "งอน",
        "side": "left",

        "left_sprite": "bunnynon_ngoi.png",
        "right_sprite": "kaitong_angry.png",

        "choices": [
            ("เค้าขอโทษ เค้ารักเบ้บนะครับ", "love")
        ]
    },

    "laugh": {
        "speaker": "เต้าหู้",
        "text": "หัวเราะอะไร! ถึงจะอ้วน แต่ก็รักนะ 💕",
        "side": "right",

        "left_sprite": "heart_blush.png",
        "right_sprite": "tofu_laugh.png",

        "choices": [
            ("บอกรักกลับ", "love")
        ]
    },
    "sad": {
        "speaker": "ฮาร์ท",
        "text": "ล้องเล่นน้า หู้แค่ขนฟูเฉย ๆ น่า",
        "side": "right",

        "left_sprite": "heart_sad.png",
        "right_sprite": "tofu_angry.png",

        "choices": [
            ("เชอะ", "flower")
        ]
    },

    "hug": {
        "speaker": "เต้าหู้",
        "text": "ตัวนุ่มแบบนี้ กอดสบายที่สุดเลย ไม่ให้ไปไหนแล้วนะ",
        "side": "right",

        "bg": "room_night.png",
        "left_sprite": "heart_blush.png",
        "right_sprite": "tofu_hug.png",

        "choices": []
    },

    "love": {
        "speaker": "ไก่โต้ง",
        "text": "น่ารักมาก หนูรักเบ้บมาก ๆ เลย เย่ หนูขอให้วาเลนไทน์ปีต่อไปของเบ้บยังมีหนูอยู่ด้วยนะคะ",
        "side": "left",

        "left_sprite": "kaitong_happy.png",
        "right_sprite": "bunnynon_happy.png",

        "choices": []
    }

}
