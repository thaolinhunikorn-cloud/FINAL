import sqlite3

def init_db():
    conn = sqlite3.connect('ed3_english.db')
    c = conn.cursor()

    # Tạo bảng User & UserWords
    c.execute(
        '''CREATE TABLE IF NOT EXISTS users (email TEXT PRIMARY KEY, password TEXT, name TEXT, score INTEGER, correct INTEGER, wrong INTEGER)''')
    c.execute(
        '''CREATE TABLE IF NOT EXISTS user_words (user_email TEXT, word TEXT, mean TEXT, error_count INTEGER, PRIMARY KEY (user_email, word))''')

    # XÓA BẢNG CŨ ĐỂ NẠP TỪ MỚI
    c.execute("DROP TABLE IF EXISTS vocabulary")
    c.execute(
        '''CREATE TABLE vocabulary (id INTEGER PRIMARY KEY AUTOINCREMENT, topic TEXT, word TEXT, phonetic TEXT, mean TEXT, example TEXT, img TEXT)''')

    print("🚀 Đang nạp từ vựng ...")

    words_data = [
        # --- IT / Technology ---
        ("IT", "Algorithm", "/ˈælɡərɪðəm/", "Thuật toán.", "Google uses algorithms.",
         "https://i.pinimg.com/736x/80/5e/cc/805eccdc9ebee0d98b4b4cd8e0f618ab.jpg"),
        ("IT", "Database", "/ˈdeɪtəbeɪs/", "Cơ sở dữ liệu.", "SQL manages databases.",
         "https://i.pinimg.com/736x/e9/56/a0/e956a08618dd691c53c9404feba70f99.jpg"),
        ("IT", "Frontend", "/ˈfrʌntˌɛnd/", "Lập trình giao diện.", "UI UX design.",
         "https://i.pinimg.com/736x/3d/1b/e1/3d1be14e358efc04d4968071e5e0a2ad.jpg"),
        ("IT", "Backend", "/ˈbækˌɛnd/", "Lập trình xử lý (Server).", "Python backend code.",
         "https://i.pinimg.com/736x/68/b0/65/68b065a86ecb4df84be6dada37079d8c.jpg"),
        ("IT", "Cloud", "/klaʊd/", "Điện toán đám mây.", "Data in the cloud.",
         "https://i.pinimg.com/1200x/da/c6/2d/dac62d8c29832d3cd8d9440879362906.jpg"),
        ("IT", "Bug", "/bʌɡ/", "Lỗi phần mềm.", "Fixing a bug.",
         "https://i.pinimg.com/736x/0e/e1/b0/0ee1b0e69e1df4484c8a37791c913d5b.jpg"),
        ("IT", "Encryption", "/ɪnˈkrɪpʃn/", "Mã hóa.", "Data encryption.",
         "https://i.pinimg.com/1200x/cc/54/a4/cc54a4225f561ce52268462378e8f0b3.jpg"),
        ("IT", "Firewall", "/ˈfaɪəwɔːl/", "Tường lửa (Bảo mật).", "Firewall blocks hackers.",
         "https://i.pinimg.com/736x/9b/bd/95/9bbd957455c00ff15d9c62bf7a99ddb0.jpg"),
        ("IT", "Bandwidth", "/ˈbændwɪdθ/", "Băng thông mạng.", "High bandwidth speed.",
         "https://i.pinimg.com/1200x/17/32/9a/17329ad50238c3f2b48045d7961e6f67.jpg"),
        ("IT", "Latency", "/ˈleɪtənsi/", "Độ trễ mạng.", "Low latency is good for gaming.",
         "https://i.pinimg.com/1200x/48/36/85/48368539f565a12d94078b67dc42b7dd.jpg"),
        ("IT", "Interface", "/ˈɪntəfeɪs/", "Giao diện.", "User friendly interface.",
         "https://i.pinimg.com/736x/3f/fe/a7/3ffea74fde1471ab10ba7f054ccb3f4f.jpg"),
        ("IT", "Syntax", "/ˈsɪntæks/", "Cú pháp lệnh.", "Python syntax is simple.",
         "https://i.pinimg.com/1200x/17/44/db/1744db3c02bddc4a345960c126863e50.jpg"),
        ("IT", "Compiler", "/kəmˈpaɪlər/", "Trình biên dịch", "Compiler converts code",
         "https://i.pinimg.com/1200x/66/0b/03/660b03551ecd72ffd597d3c8c2496754.jpg"),
        ("IT", "Repository", "/rɪˈpɒzɪtri/", "Kho chứa mã nguồn", "GitHub repository",
         "https://i.pinimg.com/736x/25/52/13/25521336366516e87a3245b4ff0e06fa.jpg"),
        ("IT", "Hardware", "/ˈhɑːdweər/", "Phần cứng máy tính", "Upgrade your hardware",
         "https://i.pinimg.com/736x/20/ac/c0/20acc08ca550167f4b69240cb9caa68f.jpg"),
        ("IT", "Software", "/ˈsɒftweər/", "Phần mềm", "Install new software",
         "https://i.pinimg.com/736x/75/69/99/756999ae700d95f81a0ac2ec2705d7e7.jpg"),
        ("IT", "Domain", "/dəˈmeɪn/", "Tên miền website", "Buy a domain name",
         "https://i.pinimg.com/1200x/5c/04/4d/5c044dfa3ddd5ef809f1c8e473d9bf35.jpg"),
        # --- UNIVERSITY ---
        ("University", "Scholarship", "/ˈskɒləʃɪp/", "Học bổng", "Full scholarship",
         "https://i.pinimg.com/736x/2a/07/dc/2a07dc13c1f6ea25d25d7ca3c296103e.jpg"),
        ("University", "Deadline", "/ˈdedlaɪn/", "Hạn chót", "Deadline is coming",
         "https://i.pinimg.com/736x/65/94/43/659443954690a376ecb273dabd39fd7d.jpg"),
        ("University", "Tuition", "/tjuˈɪʃn/", "Học phí", "Paying tuition",
         "https://i.pinimg.com/1200x/0f/e8/32/0fe832bcb31e4c06cfb1100e344107f0.jpg"),
        ("University", "Dormitory", "/ˈdɔːmətri/", "Ký túc xá", "Student room",
         "https://i.pinimg.com/1200x/91/73/1e/91731e24a6cd7f3f36900b00877151ea.jpg"),
        ("University", "Thesis", "/ˈθiːsɪs/", "Luận văn", "Graduation thesis",
         "https://i.pinimg.com/736x/4f/96/d6/4f96d6dbc1180f9da00e8dc007cc356b.jpg"),
        ("University", "Credit", "/ˈkrɛdɪt/", "Tín chỉ", "Course credit",
         "https://lh3.googleusercontent.com/gg/AIJ2gl8SznyTLIzxJZL_8eZRMhsn0KdiyhbtzQqM3HJD8OZ5n5o6PXANFuq0qWyWwzsNOBi8M0gRUFvWRraLJgbPE_n5z1oIs9EynEkU9Ixf6UpYIq6S03Qb55Ss1rwMakXd-v_z62vHuYCbrmpbKIZa4rMIIaBaX46lC-vLjod7r-JrEb8Nc4TlX1Er6WEGWsEnqFWBskEVnK2gdYUM47nXMojJ6XFOj91gNzMFkCz_sVyDxQXPsdSwijwPDMXgtZAcXUMPZgDLzQkbpEqymlgy3DLI2HOytSCZ1WRwSSTD_YXbplyAIO_KBMwi02fj8-ubCaA9J1loIawtnGR9a8kIbd4y=s1024-rj"),
        ("University", "Faculty", "/ˈfæklti/", "Giảng viên", "Faculty of IT",
         "https://i.pinimg.com/1200x/3e/c5/44/3ec544922e94dc5d0353f2a2ae6cb898.jpg"),
        ("University", "Alumnus", "/əˈlʌmnəs/", "Cựu sinh viên", "He is an alumnus of HUST",
         "https://i.pinimg.com/736x/e7/f4/83/e7f4834a8fef4818d61e79965c8ba3ed.jpg"),
        ("University", "Campus", "/ˈkæmpəs/", "Khuôn viên trường", "Beautiful campus",
         "https://i.pinimg.com/736x/8f/66/d2/8f66d2d2632f1abb5eff2f3e4c01fd08.jpg"),
        ("University", "Lecture", "/ˈlektʃər/", "Bài giảng", "Boring lecture",
         "https://i.pinimg.com/736x/1f/cf/3c/1fcf3c0190a76e6a0bcc3e46293786ad.jpg"),
        ("University", "Major", "/ˈmeɪdʒər/", "Chuyên ngành chính", "My major is Computer Science",
         "https://i.pinimg.com/1200x/4a/13/b2/4a13b2aed7a4bb3d540fec93e481fa70.jpg"),
        ("University", "Minor", "/ˈmaɪnər/", "Chuyên ngành phụ", "I have a minor in Art",
         "https://i.pinimg.com/736x/3e/26/24/3e2624f62ea5ace1e58c3d78849577db.jpg"),
        ("University", "Graduate", "/ˈɡrædʒuət/", "Tốt nghiệp", "I will graduate soon",
         "https://i.pinimg.com/736x/5c/c3/0d/5cc30d8fe753be2f21f99f2fec89d067.jpg"),
        ("University", "Lab", "/læb/", "Phòng thí nghiệm", "Computer lab",
         "https://i.pinimg.com/1200x/0c/6b/b7/0c6bb797b81fde16e697d5e1b7325561.jpg"),
        ("University", "Syllabus", "/ˈsɪləbəs/", "Đề cương môn học", "Read the syllabus",
         "https://i.pinimg.com/736x/fc/e7/4b/fce74b20596644bfd7816fe7788ba283.jpg"),
        ("University", "Dean", "/diːn/", "Trưởng khoa", "The Dean of the school",
         "https://scontent.fhan14-1.fna.fbcdn.net/v/t39.30808-6/616810394_1513818124082290_7479880421820267916_n.jpg?stp=cp6_dst-jpg_tt6&_nc_cat=101&ccb=1-7&_nc_sid=127cfc&_nc_eui2=AeHa0ZRw4fDroVqOCdUPjJqq6JA81BNnvrvokDzUE2e-u9LCI6VzQEx-ntPuDVDDd_qRbTxpbImQ39cF7LUl6RLM&_nc_ohc=-7W9os3xw_IQ7kNvwH_4wI2&_nc_oc=AdnuVNYpzQeKqrfX4sJy6iYM_3UVMJ2wxAXylcWXEn2ReilKFLF1mPrARJ8c1hwZzsU&_nc_zt=23&_nc_ht=scontent.fhan14-1.fna&_nc_gid=9bGX-JfSsliCU_jZazRoag&oh=00_AfrmWjUPubmoV1pYHvuxstek7x1r1fCRDlD3BSN3Wsykrw&oe=6973FBCD"),
        # --- BUSINESS ---
        ("Business", "Profit", "/ˈprɒfɪt/", "Lợi nhuận", "Net profit",
         "https://i.pinimg.com/736x/1b/21/52/1b2152a80d52415c344dfefd1776971a.jpg"),
        ("Business", "Loss", "/lɒs/", "Thua lỗ", "Financial loss",
         "https://i.pinimg.com/1200x/3a/8e/1f/3a8e1ff28bf0a9e7eaa86eeed1e5e9e0.jpg"),
        ("Business", "Asset", "/ˈæset/", "Tài sản", "Company assets",
         "https://i.pinimg.com/736x/40/68/7a/40687aa3b7f9365b5fe49178b30f2dcc.jpg"),
        ("Business", "Liability", "/ˌlaɪəˈbɪləti/", "Nợ phải trả", "Tax liability",
         "https://i.pinimg.com/736x/45/1a/df/451adf5b5616136ec5bcbbbf837968eb.jpg"),
        ("Business", "Merger", "/ˈmɜːdʒər/", "Sáp nhập công ty", "Company merger",
         "https://i.pinimg.com/736x/f4/9d/13/f49d1335860d33cbcb564cafacd3aa64.jpg"),
        ("Business", "Dividend", "/ˈdɪvɪdend/", "Cổ tức", "Stock dividend",
         "https://i.pinimg.com/736x/b3/2b/1b/b32b1bfda9570c8cff22bfc76fd79126.jpg"),
        ("Business", "Inflation", "/ɪnˈfleɪʃn/", "Lạm phát", "High inflation",
         "https://i.pinimg.com/736x/a6/30/38/a63038c45bd7541fd1b0c4fc88638002.jpg"),
        ("Business", "Recruitment", "/rɪˈkruːtmənt/", "Tuyển dụng", "Job recruitment",
         "https://i.pinimg.com/736x/a0/d1/49/a0d1490df3b05fec6d56f1a605fcd33b.jpg"),
        ("Business", "Contract", "/ˈkɒntrækt/", "Hợp đồng", "Sign a contract",
         "https://i.pinimg.com/736x/4f/aa/0a/4faa0a7aed4fdb8c83bb6ee6a0a63d6b.jpg"),
        ("Business", "Colleague", "/ˈkɒliːɡ/", "Đồng nghiệp", "Work with colleagues",
         "https://i.pinimg.com/1200x/4f/db/ae/4fdbaea1f1dc26591d6f28fdd7a5c8ff.jpg"),
        # --- EMOTION ---
        ("Emotion", "Jealous", "/ˈdʒeləs/", "Ghen tị", "Jealous of him",
         "https://i.pinimg.com/736x/3d/ac/c5/3dacc528e03a18daab1c907fb80a5d8c.jpg"),
        ("Emotion", "Curious", "/ˈkjʊəriəs/", "Tò mò", "Curious cat",
         "https://i.pinimg.com/736x/96/af/8d/96af8d60f3ef5b40a357169293974faf.jpg"),
        ("Emotion", "Bored", "/bɔːd/", "Nhàm chán", "Bored student",
         "https://i.pinimg.com/736x/dc/21/92/dc2192be6cb4a32f1d11390a3cac6d19.jpg"),
        ("Emotion", "Scared", "/skeəd/", "Sợ hãi", "Scared ghost",
         "https://i.pinimg.com/736x/07/ab/b9/07abb9d345c10813ac21311843a1c936.jpg"),
        ("Emotion", "Proud", "/praʊd/", "Tự hào", "Proud winner",
         "https://i.pinimg.com/736x/3d/7e/bc/3d7ebccf782602c7dd478d061b39df42.jpg"),
        ("Emotion", "Guilty", "/ˈɡɪlti/", "Có lỗi", "Guilty dog",
         "https://i.pinimg.com/1200x/4f/c8/2a/4fc82aaed9415e312b07f3886709bda3.jpg"),
        ("Emotion", "Shy", "/ʃaɪ/", "Ngại ngùng", "Shy girl",
         "https://i.pinimg.com/736x/c8/c4/b6/c8c4b673fb8778e2ee43ec14024e0800.jpg"),
        ("Emotion", "Excited", "/ɪkˈsaɪtɪd/", "Hào hứng", "Excited jump",
         "https://i.pinimg.com/736x/74/1d/61/741d61e24de6ed1e2f34eb8564dce206.jpg"),
        ("Emotion", "Angry", "/ˈæŋɡri/", "Tức giận", "Angry bird",
         "https://i.pinimg.com/736x/2a/18/0e/2a180e3c20f30a51bf88062f1f57a442.jpg"),
        ("Emotion", "Surprised", "/səˈpraɪzd/", "Ngạc nhiên", "Surprised eyes",
         "https://i.pinimg.com/1200x/6d/ad/e0/6dade0800e3fbc7029fc19213561390c.jpg"),
        # --- TRAVEL ---
        ("Travel", "Visa", "/ˈviːzə/", "Thị thực", "Travel visa",
         "https://i.pinimg.com/736x/9c/0b/79/9c0b79f03ca5fbb564ba26e8d4100e71.jpg"),
        ("Travel", "Customs", "/ˈkʌstəmz/", "Hải quan", "Airport customs",
         "https://i.pinimg.com/1200x/02/a7/3f/02a73f0def2b2d117becdf7c7b75bc78.jpg"),
        ("Travel", "Resort", "/rɪˈzɔːt/", "Khu nghỉ dưỡng", "Beach resort",
         "https://i.pinimg.com/1200x/11/77/eb/1177eb484a4e83fd05155430c49e1ee2.jpg"),
        ("Travel", "Cruise", "/kruːz/", "Du thuyền", "Cruise ship",
         "https://i.pinimg.com/1200x/9a/51/ce/9a51ceb71b3cd36077490fbc76c55afd.jpg"),
        ("Travel", "Passenger", "/ˈpæsɪndʒər/", "Hành khách", "Train passenger",
         "https://i.pinimg.com/736x/64/6a/89/646a8945ab3bb30fef6045fd9bf10008.jpg"),
        ("Travel", "Souvenir", "/ˌsuːvəˈnɪər/", "Quà lưu niệm", "Buy souvenirs",
         "https://i.pinimg.com/736x/97/7a/48/977a480a836be0cc7fdd9693b8285dfe.jpg"),
        ("Travel", "Guidebook", "/ˈɡaɪdbʊk/", "Sách hướng dẫn", "Travel guidebook",
         "https://i.pinimg.com/1200x/3b/b8/3f/3bb83f49b9805664a83ba427bdf2b57e.jpg"),
        ("Travel", "Currency", "/ˈkʌrənsi/", "Tiền tệ", "Exchange currency",
         "https://i.pinimg.com/1200x/7f/cd/a7/7fcda7a23c157e3245f2c94dc6075ebb.jpg"),
        ("Travel", "Departure", "/dɪˈpɑːtʃər/", "Sự khởi hành", "Departure time",
         "https://i.pinimg.com/736x/52/4d/2f/524d2fa607838fb4aafd7efc40cded69.jpg")
    ]

    c.executemany("INSERT INTO vocabulary (topic, word, phonetic, mean, example, img) VALUES (?,?,?,?,?,?)", words_data)
    conn.commit()
    conn.close()