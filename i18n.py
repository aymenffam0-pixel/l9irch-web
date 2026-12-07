"""Small translation layer for the public site.

Arabic is the source language. English and Vietnamese cover the landing page,
user portal, navigation and login screen. The owner dashboard stays Arabic.
"""
from __future__ import annotations

LANGS = ("en", "ar", "vn")
LANG_NAMES = {"en": "English", "ar": "العربية", "vn": "Tiếng Việt"}
HTML_LANG = {"en": "en", "ar": "ar", "vn": "vi"}
TEXT_DIR = {"en": "ltr", "ar": "rtl", "vn": "ltr"}

MESSAGES: dict[str, dict[str, str]] = {
    # ── navigation / footer ──────────────────────────────────────────────
    "nav_features": {"ar": "المميزات", "fr": "Fonctionnalités", "vn": "Tính năng"},
    "nav_plans": {"ar": "الباقات", "fr": "Offres", "vn": "Gói"},
    "nav_portal": {"ar": "بوابة المستخدم", "fr": "Portail", "vn": "Cổng người dùng"},
    "nav_admin": {"ar": "الإدارة", "fr": "Administration", "vn": "Quản trị"},
    "telegram": {"ar": "تيليجرام", "fr": "Telegram", "vn": "Telegram"},
    "activate_key": {"ar": "فعّل مفتاح", "fr": "Activer une clé", "vn": "Kích hoạt key"},
    "footer_note": {
        "ar": "لوحة تحكم وخدمة بروكسي مخصصة. استخدم الخدمة بمسؤولية.",
        "fr": "Panneau de contrôle et service proxy dédié. Utilisez le service de façon responsable.",
        "vn": "Bảng điều khiển và dịch vụ proxy riêng. Hãy sử dụng có trách nhiệm.",
    },
    "footer_portal": {"ar": "بوابة المستخدم", "fr": "Portail utilisateur", "vn": "Cổng người dùng"},
    "footer_cert": {"ar": "تحميل الشهادة", "fr": "Télécharger le certificat", "vn": "Tải chứng chỉ"},
    "footer_support": {"ar": "الدعم على تيليجرام", "fr": "Support Telegram", "vn": "Hỗ trợ Telegram"},
    "language": {"ar": "اللغة", "fr": "Langue", "vn": "Ngôn ngữ"},

    # ── language chooser ─────────────────────────────────────────────────
    "lang_title": {
        "ar": "اختر لغتك · Choose your language · Chọn ngôn ngữ",
        "fr": "Choose your language · اختر لغتك · Chọn ngôn ngữ",
        "vn": "Choose your language · اختر لغتك · Chọn ngôn ngữ",
    },
    "lang_sub": {
        "ar": "سيتم حفظ اختيارك، ولن نسألك مرة أخرى.",
        "fr": "Votre choix sera enregistré. Nous ne le demanderons plus.",
        "vn": "Lựa chọn của bạn sẽ được lưu. Chúng tôi sẽ không hỏi lại.",
    },
    "lang_once": {
        "ar": "يظهر هذا السؤال مرة واحدة فقط.",
        "fr": "Cette question n'apparaît qu'une seule fois.",
        "vn": "Câu hỏi này chỉ xuất hiện một lần.",
    },

    # ── landing hero ─────────────────────────────────────────────────────
    "hero_title_1": {"ar": "بروكسي", "fr": "Proxy", "vn": "Proxy"},
    "hero_title_2": {"ar": "Assembly", "fr": "Assembly", "vn": "Assembly"},
    "hero_title_3": {
        "ar": "أسرع. أنظف. تحت سيطرتك.",
        "fr": "Rapide. Propre. Sous votre contrôle.",
        "vn": "Nhanh. Sạch. Trong tầm kiểm soát.",
    },
    "hero_lead": {
        "ar": "تجربة اتصال مصممة للسرعة والاستقرار، مع بوابة تفعيل فورية، متابعة اشتراك، وتحميل شهادة الأمان من مكان واحد.",
        "fr": "Une expérience de connexion pensée pour la vitesse et la stabilité, avec activation instantanée, suivi de l'abonnement et certificat de sécurité au même endroit.",
        "vn": "Trải nghiệm kết nối được thiết kế cho tốc độ và sự ổn định, với kích hoạt tức thì, theo dõi gói và tải chứng chỉ bảo mật tại một nơi.",
    },
    "hero_cta_activate": {"ar": "فعّل مفتاحك الآن", "fr": "Activer votre clé", "vn": "Kích hoạt key ngay"},
    "hero_cta_telegram": {"ar": "اشترك عبر تيليجرام", "fr": "Rejoindre Telegram", "vn": "Tham gia Telegram"},
    "hero_point_1": {"ar": "تفعيل فوري", "fr": "Activation instantanée", "vn": "Kích hoạt tức thì"},
    "hero_point_2": {"ar": "ربط IP تلقائي", "fr": "Liaison IP automatique", "vn": "Liên kết IP tự động"},
    "hero_point_3": {"ar": "دعم مباشر", "fr": "Support direct", "vn": "Hỗ trợ trực tiếp"},

    "state_online": {"ar": "ONLINE", "fr": "EN LIGNE", "vn": "TRỰC TUYẾN"},
    "state_maintenance": {"ar": "MAINTENANCE", "fr": "MAINTENANCE", "vn": "BẢO TRÌ"},
    "state_standby": {"ar": "STANDBY", "fr": "EN ATTENTE", "vn": "CHỜ"},

    # ── stats ────────────────────────────────────────────────────────────
    "stats_keys": {"ar": "مفتاح إجمالي", "fr": "Clés au total", "vn": "Tổng số key"},
    "stats_ips": {"ar": "IP نشط", "fr": "IP actives", "vn": "IP hoạt động"},
    "stats_resellers": {"ar": "بائع معتمد", "fr": "Revendeurs", "vn": "Đại lý"},
    "stats_features": {"ar": "Feature مفعّلة", "fr": "Fonctionnalités actives", "vn": "Tính năng hoạt động"},

    # ── features ─────────────────────────────────────────────────────────
    "features_eyebrow": {"ar": "WHY L9IRCH", "fr": "POURQUOI L9IRCH", "vn": "VÌ SAO L9IRCH"},
    "features_title": {
        "ar": "كل ما تحتاجه في لوحة واحدة",
        "fr": "Tout ce qu'il faut dans un seul panneau",
        "vn": "Mọi thứ bạn cần trong một bảng điều khiển",
    },
    "features_lead": {
        "ar": "بنية خفيفة، تحكم واضح، وتجربة لا تشتت انتباهك.",
        "fr": "Une architecture légère, un contrôle clair et une expérience sans distraction.",
        "vn": "Kiến trúc nhẹ, kiểm soát rõ ràng và trải nghiệm không xao nhãng.",
    },
    "feature_speed_title": {"ar": "استجابة سريعة", "fr": "Réponse rapide", "vn": "Phản hồi nhanh"},
    "feature_speed_desc": {
        "ar": "اتصال مباشر بزمن استجابة منخفض، مصمم للاستخدام اليومي الثقيل.",
        "fr": "Connexion directe à faible latence, pensée pour un usage quotidien intensif.",
        "vn": "Kết nối trực tiếp với độ trễ thấp, phù hợp sử dụng hàng ngày.",
    },
    "feature_security_title": {"ar": "حماية وتحكم", "fr": "Sécurité et contrôle", "vn": "Bảo mật và kiểm soát"},
    "feature_security_desc": {
        "ar": "ربط المفتاح بعنوان IP محدد، مع إمكانية المراجعة والإيقاف من لوحة المالك.",
        "fr": "Liez la clé à une adresse IP précise, avec vérification et suspension depuis le panneau propriétaire.",
        "vn": "Liên kết key với địa chỉ IP cụ thể, có thể kiểm tra và tạm dừng từ bảng quản trị.",
    },
    "feature_instant_title": {"ar": "تفعيل فوري", "fr": "Activation instantanée", "vn": "Kích hoạt tức thì"},
    "feature_instant_desc": {
        "ar": "أدخل المفتاح وعنوان الـ IP، وسيتم تفعيل الاشتراك مباشرة دون انتظار.",
        "fr": "Saisissez la clé et l'adresse IP : l'abonnement est activé immédiatement, sans attente.",
        "vn": "Nhập key và địa chỉ IP, gói sẽ được kích hoạt ngay không cần chờ.",
    },
    "feature_tracking_title": {"ar": "متابعة واضحة", "fr": "Suivi clair", "vn": "Theo dõi rõ ràng"},
    "feature_tracking_desc": {
        "ar": "اعرف حالة مفتاحك، المدة المتبقية، والـ IP المرتبط في أي وقت.",
        "fr": "Consultez l'état de votre clé, le temps restant et l'IP liée à tout moment.",
        "vn": "Xem trạng thái key, thời gian còn lại và IP liên kết bất cứ lúc nào.",
    },
    "feature_cert_title": {"ar": "شهادة جاهزة", "fr": "Certificat prêt", "vn": "Chứng chỉ sẵn sàng"},
    "feature_cert_desc": {
        "ar": "حمّل شهادة الأمان مباشرة من الموقع وجهّز جهازك للاتصال.",
        "fr": "Téléchargez le certificat de sécurité directement depuis le site et préparez votre appareil.",
        "vn": "Tải chứng chỉ bảo mật trực tiếp từ trang và chuẩn bị thiết bị để kết nối.",
    },
    "feature_support_title": {"ar": "دعم مباشر", "fr": "Support direct", "vn": "Hỗ trợ trực tiếp"},
    "feature_support_desc": {
        "ar": "فريق الدعم متاح عبر تيليجرام للإجابة على أسئلتك وحل أي عائق.",
        "fr": "L'équipe support est disponible sur Telegram pour répondre à vos questions.",
        "vn": "Đội hỗ trợ có mặt trên Telegram để trả lời câu hỏi và xử lý vướng mắc.",
    },

    # ── how it works ─────────────────────────────────────────────────────
    "how_eyebrow": {"ar": "HOW IT WORKS", "fr": "COMMENT ÇA MARCHE", "vn": "CÁCH HOẠT ĐỘNG"},
    "how_title": {"ar": "ثلاث خطوات فقط", "fr": "Seulement trois étapes", "vn": "Chỉ ba bước"},
    "step_1_title": {"ar": "احصل على مفتاح", "fr": "Obtenez une clé", "vn": "Nhận key"},
    "step_1_desc": {
        "ar": "اطلب مفتاحك من البوت أو من أحد البائعين المعتمدين.",
        "fr": "Demandez votre clé au bot ou à un revendeur agréé.",
        "vn": "Yêu cầu key từ bot hoặc đại lý được ủy quyền.",
    },
    "step_2_title": {"ar": "فعّله من البوابة", "fr": "Activez depuis le portail", "vn": "Kích hoạt từ cổng"},
    "step_2_desc": {
        "ar": "أدخل المفتاح وعنوان IP، ثم اضغط تفعيل. الأمر يستغرق ثواني.",
        "fr": "Saisissez la clé et l'IP, puis cliquez sur activer. Cela prend quelques secondes.",
        "vn": "Nhập key và IP, sau đó nhấn kích hoạt. Chỉ mất vài giây.",
    },
    "step_3_title": {"ar": "اتصل واستمتع", "fr": "Connectez-vous et profitez", "vn": "Kết nối và tận hưởng"},
    "step_3_desc": {
        "ar": "حمّل الشهادة، اضبط البروكسي، وابدأ استخدامك.",
        "fr": "Téléchargez le certificat, configurez le proxy et commencez.",
        "vn": "Tải chứng chỉ, cấu hình proxy và bắt đầu sử dụng.",
    },

    # ── plans ────────────────────────────────────────────────────────────
    "plans_eyebrow": {"ar": "PLANS", "fr": "OFFRES", "vn": "GÓI"},
    "plans_title": {"ar": "باقات مرنة", "fr": "Offres flexibles", "vn": "Gói linh hoạt"},
    "plans_lead": {
        "ar": "اختر المدة المناسبة. الأسعار والتفاصيل عبر تيليجرام.",
        "fr": "Choisissez la durée adaptée. Prix et détails sur Telegram.",
        "vn": "Chọn thời hạn phù hợp. Giá và chi tiết trên Telegram.",
    },
    "plan_1_title": {"ar": "يوم واحد", "fr": "1 jour", "vn": "1 ngày"},
    "plan_1_desc": {"ar": "تجربة سريعة", "fr": "Essai rapide", "vn": "Dùng thử nhanh"},
    "plan_2_title": {"ar": "7 أيام", "fr": "7 jours", "vn": "7 ngày"},
    "plan_2_desc": {"ar": "الأكثر اختياراً", "fr": "Le plus choisi", "vn": "Được chọn nhiều nhất"},
    "plan_3_title": {"ar": "30 يوم", "fr": "30 jours", "vn": "30 ngày"},
    "plan_3_desc": {"ar": "للاستخدام الطويل", "fr": "Pour un usage prolongé", "vn": "Cho sử dụng lâu dài"},
    "plan_feature_key": {"ar": "مفتاح واحد", "fr": "Une clé", "vn": "Một key"},
    "plan_feature_ip": {"ar": "ربط IP واحد", "fr": "Une IP liée", "vn": "Một IP liên kết"},
    "plan_feature_support": {"ar": "دعم أساسي", "fr": "Support standard", "vn": "Hỗ trợ cơ bản"},
    "plan_feature_priority": {"ar": "دعم أولوية", "fr": "Support prioritaire", "vn": "Hỗ trợ ưu tiên"},
    "plan_feature_direct": {"ar": "دعم مباشر", "fr": "Support direct", "vn": "Hỗ trợ trực tiếp"},
    "plan_cta": {"ar": "اطلب المفتاح", "fr": "Obtenir la clé", "vn": "Nhận key"},

    # ── status / FAQ / CTA ───────────────────────────────────────────────
    "status_eyebrow": {"ar": "SERVICE STATUS", "fr": "ÉTAT DU SERVICE", "vn": "TRẠNG THÁI DỊCH VỤ"},
    "status_online_title": {"ar": "الخدمة تعمل الآن", "fr": "Le service est en ligne", "vn": "Dịch vụ đang hoạt động"},
    "status_maintenance_title": {"ar": "صيانة مؤقتة", "fr": "Maintenance temporaire", "vn": "Bảo trì tạm thời"},
    "status_idle_title": {"ar": "الخدمة في وضع الاستعداد", "fr": "Service en attente", "vn": "Dịch vụ đang chờ"},
    "status_online_desc": {"ar": "كل الأنظمة تعمل بشكل طبيعي.", "fr": "Tous les systèmes fonctionnent normalement.", "vn": "Mọi hệ thống hoạt động bình thường."},
    "status_maintenance_desc": {"ar": "نعيد ضبط الخدمة، عدّ لاحقاً.", "fr": "Le service est en maintenance, revenez plus tard.", "vn": "Dịch vụ đang bảo trì, vui lòng quay lại sau."},
    "status_idle_desc": {"ar": "سيتم تشغيل البروكسي من لوحة البوت.", "fr": "Le proxy sera démarré depuis le panneau du bot.", "vn": "Proxy sẽ được khởi động từ bảng điều khiển bot."},
    "status_up": {"ar": "UP", "fr": "UP", "vn": "UP"},
    "status_down": {"ar": "DOWN", "fr": "DOWN", "vn": "DOWN"},
    "faq_eyebrow": {"ar": "FAQ", "fr": "FAQ", "vn": "FAQ"},
    "faq_title": {"ar": "أسئلة سريعة", "fr": "Questions rapides", "vn": "Câu hỏi nhanh"},
    "faq_q1": {"ar": "كيف أعرف أن المفتاح يعمل؟", "fr": "Comment savoir si la clé fonctionne ?", "vn": "Làm sao biết key hoạt động?"},
    "faq_a1": {
        "ar": "بعد التفعيل من البوابة، ستظهر حالة المفتاح ووقت الانتهاء. يمكنك أيضاً استخدام نموذج «فحص الحالة» في أي وقت.",
        "fr": "Après activation depuis le portail, l'état de la clé et la date d'expiration s'affichent. Vous pouvez aussi utiliser « Vérifier l'état » à tout moment.",
        "vn": "Sau khi kích hoạt từ cổng, trạng thái key và ngày hết hạn sẽ hiển thị. Bạn cũng có thể dùng « Kiểm tra trạng thái » bất cứ lúc nào.",
    },
    "faq_q2": {"ar": "هل يمكن تغيير الـ IP بعد التفعيل؟", "fr": "Peut-on changer l'IP après activation ?", "vn": "Có thể đổi IP sau khi kích hoạt không?"},
    "faq_a2": {
        "ar": "نعم، من خلال البوت أو لوحة الإدارة. راجع الدعم إذا احتجت مساعدة.",
        "fr": "Oui, via le bot ou le panneau d'administration. Contactez le support si besoin.",
        "vn": "Có, qua bot hoặc bảng quản trị. Liên hệ hỗ trợ nếu cần.",
    },
    "faq_q3": {"ar": "ماذا أحتاج قبل الاتصال؟", "fr": "Que faut-il avant de se connecter ?", "vn": "Cần gì trước khi kết nối?"},
    "faq_a3": {
        "ar": "مفتاحاً مفعّلاً، عنوان IP مربوطاً، وشهادة الأمان المحمّلة من الموقع.",
        "fr": "Une clé activée, une adresse IP liée et le certificat de sécurité téléchargé depuis le site.",
        "vn": "Key đã kích hoạt, địa chỉ IP đã liên kết và chứng chỉ bảo mật đã tải từ trang.",
    },
    "faq_q4": {"ar": "أين أجد البوت؟", "fr": "Où trouver le bot ?", "vn": "Tìm bot ở đâu?"},
    "faq_a4": {
        "ar": "من خلال قناة التيليجرام الرسمية. اضغط زر «تيليجرام» في الأعلى.",
        "fr": "Via la chaîne Telegram officielle. Cliquez sur « Telegram » en haut.",
        "vn": "Qua kênh Telegram chính thức. Nhấn « Telegram » ở trên.",
    },
    "cta_eyebrow": {"ar": "READY?", "fr": "PRÊT ?", "vn": "SẴN SÀNG?"},
    "cta_title": {"ar": "جاهز تبدأ؟", "fr": "Prêt à commencer ?", "vn": "Sẵn sàng bắt đầu?"},
    "cta_desc": {
        "ar": "فعّل مفتاحك الآن، أو تواصل معنا للحصول على مفتاح جديد.",
        "fr": "Activez votre clé maintenant, ou contactez-nous pour une nouvelle clé.",
        "vn": "Kích hoạt key ngay, hoặc liên hệ để nhận key mới.",
    },
    "cta_portal": {"ar": "بوابة التفعيل", "fr": "Portail d'activation", "vn": "Cổng kích hoạt"},

    # ── portal ───────────────────────────────────────────────────────────
    "portal_eyebrow": {"ar": "USER PORTAL", "fr": "PORTAIL UTILISATEUR", "vn": "CỔNG NGƯỜI DÙNG"},
    "portal_title": {"ar": "بوابة المستخدم", "fr": "Portail utilisateur", "vn": "Cổng người dùng"},
    "portal_lead": {
        "ar": "فعّل مفتاحك، اربطه بعنوان IP، وتابع اشتراكك من مكان واحد.",
        "fr": "Activez votre clé, liez-la à une IP et suivez votre abonnement au même endroit.",
        "vn": "Kích hoạt key, liên kết với IP và theo dõi gói tại một nơi.",
    },
    "maintenance_alert": {
        "ar": "وضع الصيانة: التفعيل متوقف مؤقتاً حفاظاً على عدّادات الاشتراكات. عدّ لاحقاً.",
        "fr": "Maintenance : l'activation est temporairement suspendue pour préserver les compteurs. Revenez plus tard.",
        "vn": "Bảo trì: kích hoạt tạm dừng để bảo toàn thời hạn. Vui lòng quay lại sau.",
    },
    "activate_title": {"ar": "تفعيل مفتاح", "fr": "Activer une clé", "vn": "Kích hoạt key"},
    "activate_desc": {
        "ar": "أدخل المفتاح وعنوان الـ IP الذي ستستخدمه.",
        "fr": "Saisissez la clé et l'adresse IP que vous utiliserez.",
        "vn": "Nhập key và địa chỉ IP bạn sẽ sử dụng.",
    },
    "key_label": {"ar": "مفتاح التفعيل", "fr": "Clé d'activation", "vn": "Key kích hoạt"},
    "ip_label": {"ar": "عنوان IP", "fr": "Adresse IP", "vn": "Địa chỉ IP"},
    "detect_ip": {"ar": "اكتشف IP", "fr": "Détecter l'IP", "vn": "Phát hiện IP"},
    "ip_hint": {
        "ar": "استخدم نفس الـ IP الذي سيتصل منه الجهاز.",
        "fr": "Utilisez l'IP depuis laquelle l'appareil se connectera.",
        "vn": "Dùng đúng IP mà thiết bị sẽ kết nối.",
    },
    "uid_label": {"ar": "معرّف تيليجرام (اختياري)", "fr": "ID Telegram (optionnel)", "vn": "Telegram ID (tùy chọn)"},
    "uid_hint": {
        "ar": "يساعد الدعم على ربط الاشتراك بحسابك.",
        "fr": "Aide le support à relier l'abonnement à votre compte.",
        "vn": "Giúp hỗ trợ liên kết gói với tài khoản của bạn.",
    },
    "activate_button": {"ar": "تفعيل المفتاح", "fr": "Activer la clé", "vn": "Kích hoạt key"},
    "or": {"ar": "أو", "fr": "ou", "vn": "hoặc"},
    "status_label": {"ar": "فحص حالة مفتاح", "fr": "Vérifier l'état d'une clé", "vn": "Kiểm tra trạng thái key"},
    "status_placeholder": {"ar": "أدخل المفتاح لعرض الحالة", "fr": "Saisissez la clé pour voir l'état", "vn": "Nhập key để xem trạng thái"},
    "check_button": {"ar": "فحص", "fr": "Vérifier", "vn": "Kiểm tra"},
    "key_status": {"ar": "KEY STATUS", "fr": "ÉTAT DE LA CLÉ", "vn": "TRẠNG THÁI KEY"},
    "result_ip": {"ar": "الـ IP", "fr": "IP", "vn": "IP"},
    "result_expires": {"ar": "ينتهي في", "fr": "Expire le", "vn": "Hết hạn"},
    "result_remaining": {"ar": "المتبقي", "fr": "Restant", "vn": "Còn lại"},
    "result_duration": {"ar": "المدة الأصلية", "fr": "Durée initiale", "vn": "Thời hạn ban đầu"},
    "result_unused_hint": {
        "ar": "المفتاح جاهز للتفعيل — أدخل الـ IP واضغط «تفعيل المفتاح».",
        "fr": "La clé est prête : saisissez l'IP et cliquez sur « Activer la clé ».",
        "vn": "Key sẵn sàng: nhập IP và nhấn « Kích hoạt key ».",
    },
    "result_active_hint": {
        "ar": "الاشتراك نشط. إذا انتهت المباراة، اخرج من اللعبة وأعد الدخول.",
        "fr": "Abonnement actif. Après une partie, quittez le jeu et relancez-le.",
        "vn": "Gói đang hoạt động. Sau trận đấu, hãy thoát game và vào lại.",
    },
    "result_expired_hint": {
        "ar": "انتهت مدة هذا الاشتراك. اطلب مفتاحاً جديداً للمتابعة.",
        "fr": "Cet abonnement a expiré. Demandez une nouvelle clé pour continuer.",
        "vn": "Gói này đã hết hạn. Yêu cầu key mới để tiếp tục.",
    },
    "result_banned_hint": {"ar": "هذا الـ IP محظور. راجع الدعم.", "fr": "Cette IP est bloquée. Contactez le support.", "vn": "IP này bị chặn. Liên hệ hỗ trợ."},
    "reminder_title": {"ar": "تذكير بعد المباراة", "fr": "Rappel après la partie", "vn": "Nhắc nhở sau trận"},
    "reminder_text": {
        "ar": "بعد انتهاء كل مباراة: اخرج من اللعبة ثم أعد الدخول لضمان تحديث الاتصال.",
        "fr": "Après chaque partie : quittez le jeu puis relancez-le pour actualiser la connexion.",
        "vn": "Sau mỗi trận: thoát game rồi vào lại để làm mới kết nối.",
    },
    "reminder_chip": {"ar": "REMINDER", "fr": "RAPPEL", "vn": "NHẮC NHỞ"},
    "demo_keys_title": {"ar": "مفاتيح تجريبية", "fr": "Clés de démo", "vn": "Key demo"},
    "demo_keys_desc": {"ar": "جاهزة للتفعيل في هذه النسخة.", "fr": "Prêtes à activer dans cette version.", "vn": "Sẵn sàng kích hoạt trong bản này."},
    "cert_title": {"ar": "شهادة الأمان", "fr": "Certificat de sécurité", "vn": "Chứng chỉ bảo mật"},
    "cert_desc": {"ar": "حمّل الشهادة قبل ضبط البروكسي.", "fr": "Téléchargez le certificat avant de configurer le proxy.", "vn": "Tải chứng chỉ trước khi cấu hình proxy."},
    "cert_button": {"ar": "تحميل الشهادة", "fr": "Télécharger le certificat", "vn": "Tải chứng chỉ"},
    "before_title": {"ar": "قبل الاتصال", "fr": "Avant de vous connecter", "vn": "Trước khi kết nối"},
    "before_1": {"ar": "فعّل المفتاح واربط الـ IP.", "fr": "Activez la clé et liez l'IP.", "vn": "Kích hoạt key và liên kết IP."},
    "before_2": {"ar": "حمّل الشهادة وثبّتها على الجهاز.", "fr": "Téléchargez et installez le certificat.", "vn": "Tải và cài chứng chỉ trên thiết bị."},
    "before_3": {"ar": "اضبط البروكسي على المنفذ الصحيح.", "fr": "Configurez le proxy sur le bon port.", "vn": "Cấu hình proxy đúng cổng."},

    # ── status labels ────────────────────────────────────────────────────
    "status_unused": {"ar": "متاح", "fr": "Disponible", "vn": "Khả dụng"},
    "status_used": {"ar": "نشط", "fr": "Actif", "vn": "Hoạt động"},
    "status_banned": {"ar": "محظور", "fr": "Bloqué", "vn": "Bị chặn"},
    "status_expired": {"ar": "منتهي", "fr": "Expiré", "vn": "Hết hạn"},

    # ── portal errors / flash ────────────────────────────────────────────
    "error_key_required": {"ar": "أدخل مفتاح التفعيل أولاً.", "fr": "Saisissez d'abord la clé.", "vn": "Nhập key trước."},
    "error_key_missing": {"ar": "المفتاح غير موجود. تحقق من الكتابة.", "fr": "Clé introuvable. Vérifiez la saisie.", "vn": "Không tìm thấy key. Kiểm tra lại."},
    "error_ip_invalid": {"ar": "عنوان IP غير صالح. مثال: 203.0.113.10", "fr": "Adresse IP invalide. Exemple : 203.0.113.10", "vn": "Địa chỉ IP không hợp lệ. Ví dụ: 203.0.113.10"},
    "error_uid_invalid": {"ar": "معرّف تيليجرام يجب أن يكون أرقاماً فقط.", "fr": "L'ID Telegram doit contenir uniquement des chiffres.", "vn": "Telegram ID chỉ được chứa số."},
    "error_maintenance": {"ar": "الخدمة في وضع الصيانة حالياً. عدّل الاشتراك لاحقاً.", "fr": "Le service est en maintenance. Réessayez plus tard.", "vn": "Dịch vụ đang bảo trì. Thử lại sau."},
    "error_ip_used": {"ar": "هذا الـ IP مرتبط بمفتاح آخر. استخدم IP مختلفاً أو راجع الدعم.", "fr": "Cette IP est liée à une autre clé. Utilisez une autre IP ou contactez le support.", "vn": "IP này đã liên kết với key khác. Dùng IP khác hoặc liên hệ hỗ trợ."},
    "error_key_used_other": {"ar": "المفتاح مستخدم على IP آخر: {ip}", "fr": "Clé déjà utilisée sur une autre IP : {ip}", "vn": "Key đã dùng trên IP khác: {ip}"},
    "error_key_banned": {"ar": "هذا المفتاح محظور.", "fr": "Cette clé est bloquée.", "vn": "Key này bị chặn."},
    "error_key_expired": {"ar": "هذا المفتاح منتهي. اطلب مفتاحاً جديداً.", "fr": "Cette clé a expiré. Demandez une nouvelle clé.", "vn": "Key này đã hết hạn. Yêu cầu key mới."},
    "success_activated": {"ar": "تم تفعيل المفتاح وربطه بالـ IP بنجاح.", "fr": "Clé activée et liée à l'IP avec succès.", "vn": "Kích hoạt key và liên kết IP thành công."},
    "info_same_ip": {"ar": "هذا المفتاح نشط بالفعل على نفس الـ IP.", "fr": "Cette clé est déjà active sur cette IP.", "vn": "Key này đã hoạt động trên IP này."},

    # ── login ────────────────────────────────────────────────────────────
    "login_eyebrow": {"ar": "OWNER ACCESS", "fr": "ACCÈS PROPRIÉTAIRE", "vn": "TRUY CẬP CHỦ SỞ HỮU"},
    "login_title": {"ar": "لوحة الإدارة", "fr": "Panneau d'administration", "vn": "Bảng quản trị"},
    "login_sub": {"ar": "أدخل كلمة مرور المالك للمتابعة.", "fr": "Saisissez le mot de passe propriétaire.", "vn": "Nhập mật khẩu chủ sở hữu."},
    "login_password": {"ar": "كلمة المرور", "fr": "Mot de passe", "vn": "Mật khẩu"},
    "login_button": {"ar": "دخول", "fr": "Connexion", "vn": "Đăng nhập"},
    "login_demo": {"ar": "نسخة تجريبية: كلمة المرور الافتراضية", "fr": "Démo : mot de passe par défaut", "vn": "Bản demo: mật khẩu mặc định"},
    "login_back": {"ar": "العودة للرئيسية", "fr": "Retour à l'accueil", "vn": "Về trang chủ"},
}


def normalize_lang(value: str | None) -> str:
    value = (value or "").strip().lower()
    # Old French cookies are migrated to English because FR was replaced.
    if value in ("en", "english", "fr", "français", "french"):
        return "en"
    if value in ("vn", "vi", "vietnamese", "tiếng việt"):
        return "vn"
    if value in ("ar", "arabic", "العربية"):
        return "ar"
    return "ar"


def translate(lang: str, key: str) -> str:
    entry = MESSAGES.get(key)
    if not entry:
        return key
    return entry.get(lang) or entry.get("ar") or key

# English replaces French in the selector. The old `fr` strings stay in the
# table only so an old `l9irch_lang=fr` cookie can migrate to English.
EN: dict[str, str] = {
    "nav_features": "Features",
    "nav_plans": "Plans",
    "nav_portal": "User portal",
    "nav_admin": "Admin",
    "telegram": "Telegram",
    "activate_key": "Activate key",
    "footer_note": "Dedicated proxy service and control panel. Use the service responsibly.",
    "footer_portal": "User portal",
    "footer_cert": "Download certificate",
    "footer_support": "Telegram support",
    "language": "Language",
    "lang_title": "Choose your language · اختر لغتك · Chọn ngôn ngữ",
    "lang_sub": "Your choice will be saved. We will not ask again.",
    "lang_once": "This question appears only once.",
    "hero_title_1": "Proxy",
    "hero_title_2": "Assembly",
    "hero_title_3": "Faster. Cleaner. Under your control.",
    "hero_lead": "A connection experience built for speed and stability, with instant activation, subscription tracking and the security certificate in one place.",
    "hero_cta_activate": "Activate your key",
    "hero_cta_telegram": "Join us on Telegram",
    "hero_point_1": "Instant activation",
    "hero_point_2": "Automatic IP binding",
    "hero_point_3": "Direct support",
    "state_online": "ONLINE",
    "state_maintenance": "MAINTENANCE",
    "state_standby": "STANDBY",
    "stats_keys": "Total keys",
    "stats_ips": "Active IPs",
    "stats_resellers": "Resellers",
    "stats_features": "Active features",
    "features_eyebrow": "WHY L9IRCH",
    "features_title": "Everything you need in one panel",
    "features_lead": "A light architecture, clear control and a distraction-free experience.",
    "feature_speed_title": "Fast response",
    "feature_speed_desc": "A direct low-latency connection designed for heavy daily use.",
    "feature_security_title": "Security and control",
    "feature_security_desc": "Bind the key to a specific IP address, with review and suspension from the owner panel.",
    "feature_instant_title": "Instant activation",
    "feature_instant_desc": "Enter the key and IP address, and the subscription is activated immediately.",
    "feature_tracking_title": "Clear tracking",
    "feature_tracking_desc": "Check your key status, remaining time and linked IP at any time.",
    "feature_cert_title": "Certificate ready",
    "feature_cert_desc": "Download the security certificate directly from the site and prepare your device.",
    "feature_support_title": "Direct support",
    "feature_support_desc": "The support team is available on Telegram for questions and fixes.",
    "how_eyebrow": "HOW IT WORKS",
    "how_title": "Only three steps",
    "step_1_title": "Get a key",
    "step_1_desc": "Request your key from the bot or an authorized reseller.",
    "step_2_title": "Activate from the portal",
    "step_2_desc": "Enter the key and IP, then press activate. It takes seconds.",
    "step_3_title": "Connect and enjoy",
    "step_3_desc": "Download the certificate, configure the proxy and start using it.",
    "plans_eyebrow": "PLANS",
    "plans_title": "Flexible plans",
    "plans_lead": "Choose the right duration. Prices and details are on Telegram.",
    "plan_1_title": "1 day",
    "plan_1_desc": "Quick trial",
    "plan_2_title": "7 days",
    "plan_2_desc": "Most popular",
    "plan_3_title": "30 days",
    "plan_3_desc": "For long-term use",
    "plan_feature_key": "One key",
    "plan_feature_ip": "One linked IP",
    "plan_feature_support": "Standard support",
    "plan_feature_priority": "Priority support",
    "plan_feature_direct": "Direct support",
    "plan_cta": "Get the key",
    "status_eyebrow": "SERVICE STATUS",
    "status_online_title": "Service is online",
    "status_maintenance_title": "Temporary maintenance",
    "status_idle_title": "Service is on standby",
    "status_online_desc": "All systems are operating normally.",
    "status_maintenance_desc": "The service is under maintenance. Please return later.",
    "status_idle_desc": "The proxy will be started from the bot panel.",
    "status_up": "UP",
    "status_down": "DOWN",
    "faq_eyebrow": "FAQ",
    "faq_title": "Quick questions",
    "faq_q1": "How do I know the key works?",
    "faq_a1": "After activating from the portal, the key status and expiry date appear. You can also use the status check form at any time.",
    "faq_q2": "Can I change the IP after activation?",
    "faq_a2": "Yes, through the bot or the admin panel. Contact support if you need help.",
    "faq_q3": "What do I need before connecting?",
    "faq_a3": "An activated key, a linked IP address and the security certificate downloaded from the site.",
    "faq_q4": "Where do I find the bot?",
    "faq_a4": "Through the official Telegram channel. Tap the Telegram button at the top.",
    "cta_eyebrow": "READY?",
    "cta_title": "Ready to start?",
    "cta_desc": "Activate your key now, or contact us for a new key.",
    "cta_portal": "Activation portal",
    "portal_eyebrow": "USER PORTAL",
    "portal_title": "User portal",
    "portal_lead": "Activate your key, bind it to an IP address and track your subscription in one place.",
    "maintenance_alert": "Maintenance: activation is temporarily paused to preserve subscription timers. Please return later.",
    "activate_title": "Activate a key",
    "activate_desc": "Enter the key and the IP address you will use.",
    "key_label": "Activation key",
    "ip_label": "IP address",
    "detect_ip": "Detect IP",
    "ip_hint": "Use the same IP the device will connect from.",
    "uid_label": "Telegram ID (optional)",
    "uid_hint": "Helps support link the subscription to your account.",
    "activate_button": "Activate key",
    "or": "or",
    "status_label": "Check key status",
    "status_placeholder": "Enter the key to view its status",
    "check_button": "Check",
    "key_status": "KEY STATUS",
    "result_ip": "IP",
    "result_expires": "Expires",
    "result_remaining": "Remaining",
    "result_duration": "Original duration",
    "result_unused_hint": "The key is ready: enter the IP and press “Activate key”.",
    "result_active_hint": "Subscription active. After a match, exit the game and re-enter.",
    "result_expired_hint": "This subscription has expired. Request a new key to continue.",
    "result_banned_hint": "This IP is blocked. Contact support.",
    "reminder_title": "After-match reminder",
    "reminder_text": "After every match: exit the game and re-enter to refresh the connection.",
    "reminder_chip": "REMINDER",
    "demo_keys_title": "Demo keys",
    "demo_keys_desc": "Ready to activate in this version.",
    "cert_title": "Security certificate",
    "cert_desc": "Download the certificate before configuring the proxy.",
    "cert_button": "Download certificate",
    "before_title": "Before connecting",
    "before_1": "Activate the key and bind the IP.",
    "before_2": "Download and install the certificate.",
    "before_3": "Configure the proxy on the correct port.",
    "status_unused": "Available",
    "status_used": "Active",
    "status_banned": "Blocked",
    "status_expired": "Expired",
    "error_key_required": "Enter the activation key first.",
    "error_key_missing": "Key not found. Check your input.",
    "error_ip_invalid": "Invalid IP address. Example: 203.0.113.10",
    "error_uid_invalid": "Telegram ID must contain digits only.",
    "error_maintenance": "The service is under maintenance. Try again later.",
    "error_ip_used": "This IP is linked to another key. Use a different IP or contact support.",
    "error_key_used_other": "Key already used on another IP: {ip}",
    "error_key_banned": "This key is blocked.",
    "error_key_expired": "This key has expired. Request a new key.",
    "success_activated": "Key activated and linked to the IP successfully.",
    "info_same_ip": "This key is already active on the same IP.",
    "login_eyebrow": "OWNER ACCESS",
    "login_title": "Admin panel",
    "login_sub": "Enter the owner password to continue.",
    "login_password": "Password",
    "login_button": "Sign in",
    "login_demo": "Demo: default password",
    "login_back": "Back to home",
}

for _key, _entry in MESSAGES.items():
    _entry["en"] = EN.get(_key, _entry.get("fr", _key))

_missing_en = [key for key, entry in MESSAGES.items() if not entry.get("en")]
if _missing_en:
    raise RuntimeError(f"missing English translations: {_missing_en}")
