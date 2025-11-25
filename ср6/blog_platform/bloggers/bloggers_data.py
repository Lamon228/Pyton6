# bloggers_data.py

class BloggerData:
    def __init__(self):
        self.bloggers = {
            1: {
                "name": "Дизель Студио",
                "category": "Шоу",
                "description": "Популярне гумористичне шоу.",
                "social": {
                    "instagram": "instagram.com/dizelstudio",
                    "youtube": "https://www.youtube.com/channel/UC35OyVD-LCPDC8tRHoN1Sbg?sub_confirmation=1"
                },
                "posts": ["Концерт", "Гумор", "Сцена"],
            },
            2: {
                "name": "Жабагадюка",
                "category": "Підкаст",
                "description": "Шоу.",
                "social": {
                    "instagram": "instagram.com/jabagaduka_?igshid=YmMyMTA2M2Y=",
                    "youtube": "https://www.youtube.com/@jabagaduka"
                },
                "posts": ["Серйозна розмова", "інтервью", "Підкаст"],
            },
        }

        self.news = [
            "Анонс нового концерту ",
            "Нове відео дуже серйозна розмова",
        ]

    def get_all_bloggers(self):
        return self.bloggers

    def get_blogger_by_id(self, blogger_id):
        return self.bloggers.get(blogger_id, None)

    def get_news(self):
        return self.news
