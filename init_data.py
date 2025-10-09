from app import app, db, Admin, Contact, Summary, Education, Project, SkillCategory
from werkzeug.security import generate_password_hash
from dotenv import load_dotenv
import os
load_dotenv()

def init_database():
    with app.app_context():
        db.create_all()
        
        if not Admin.query.first():
            admin = Admin(
                username=os.getenv('ADMIN_USERNAME'),
                password_hash=generate_password_hash(os.getenv('ADMIN_PASSWORD'))
            )
            db.session.add(admin)
            print("✓ Admin user created")
        
        if not Contact.query.first():
            contact = Contact(
                name='عبدالعزيز محمد القديمي',
                email='eng7mi@gmail.com',
                phone='771442176'
            )
            db.session.add(contact)
            print("✓ Contact info added")
        
        if not Summary.query.first():
            summary = Summary(
                content='مطور برمجيات متخصص في الذكاء الاصطناعي، أمتلك خبرة عملية مثبتة في تصميم وتطوير حلول تقنية متكاملة من الفكرة إلى التنفيذ. أبرع في مجالات معالجة اللغات الطبيعية (NLP) والرؤية الحاسوبية (Computer Vision)، مع سجل حافل بالمشاريع التي تشمل بناء منصات تدريب نماذج لغوية، وتطوير أنظمة ذكية متقدمة.'
            )
            db.session.add(summary)
            print("✓ Professional summary added")
        
        if Education.query.count() == 0:
            education_data = [
                {
                    'degree': 'طالب جامعي - السنة الثالثة',
                    'field': 'الذكاء الاصطناعي',
                    'institution': 'جامعة الأزاري',
                    'year': '',
                    'order_index': 0
                },
                {
                    'degree': 'شهادة الثانوية العامة',
                    'field': '',
                    'institution': 'مدرسة الكويت',
                    'year': '',
                    'order_index': 1
                }
            ]
            
            for edu_data in education_data:
                education = Education(**edu_data)
                db.session.add(education)
            print("✓ Education entries added")
        
        if Project.query.count() == 0:
            projects_data = [
                {
                    'title': 'منصة متكاملة لتدريب ونشر نماذج معالجة اللغة العربية (NLP)',
                    'description': 'منصة شاملة ومستقلة قمت بتطويرها بالكامل لتسهيل دورة حياة نماذج الذكاء الاصطناعي المتخصصة في اللغة العربية، بدءاً من معالجة البيانات، مروراً بالتدريب والتقييم، وانتهاءً بالنشر كخدمات API جاهزة للاستخدام.',
                    'technologies': 'Python, PyTorch, Hugging Face Transformers, Flask, Docker, AraBERT, CAMeL Tools, Scikit-learn, Pandas',
                    'features': 'التدريب المخصص (Fine-tuning) باستخدام نماذج لغوية عربية مدربة مسبقاً، دعم مهام متعددة مثل تصنيف المشاعر والمحتوى وكشف الرسائل المزعجة، والنشر الآلي للنماذج المدربة كخدمات ويب.',
                    'role': 'تطوير المشروع بشكل فردي بالكامل، مما شمل التصميم المعماري، كتابة الكود، تدريب النماذج، والتغلب على التحديات الخاصة بمعالجة اللغة العربية.',
                    'order_index': 0
                },
                {
                    'title': 'نظام المراقبة بالكاميرا الذكية',
                    'description': 'نظام مراقبة ذكي متقدم يعتمد على تحليل الفيديو في الوقت الفعلي لأتمتة مهام المراقبة والأمان. يهدف النظام إلى توفير تحليل استباقي للأحداث بدلاً من المراقبة السلبية التقليدية.',
                    'technologies': 'Python, YOLO, OpenCV, نماذج التعرف على الوجوه',
                    'features': 'الكشف والتصنيف الفعال للكائنات والأشخاص، التحليل السلوكي لتحديد وتسجيل الأحداث المعقدة (مثل الحوادث أو المشاجرات)، استخدام بصمة الوجه، وإطلاق تنبيهات أو تنفيذ مهام محددة مسبقاً عند اكتشاف كائن أو حدث معين.',
                    'role': 'عملت ضمن فريق ثنائي، وتركزت مسؤولياتي على تطوير الواجهات البصرية (Visual Interfaces) وإدارة الخادم (Server-side logic).',
                    'order_index': 1
                },
                {
                    'title': 'تطبيق أندرويد العين الذكية',
                    'description': 'تطبيق أندرويد متكامل يهدف إلى تمكين الآباء من ممارسة رقابة شاملة وفعالة على أجهزة أطفالهم لضمان سلامتهم الرقمية.',
                    'technologies': 'Java, Android Studio, Google Firebase',
                    'features': 'تتبع ورصد وعرض الموقع، التحكم بوقت الاستخدام لكل تطبيق، التحكم باستخدام البيانات، مراقبة الدردشات من أي تطبيق، مراقبة واختيار المحتوى، اكتشاف الكلمات البذيئة أو التي يختارها المشرف.',
                    'role': 'تطوير التطبيق بشكل كامل ومستقل، بدءاً من التصميم والتكويد وحتى التكامل مع خدمات Firebase.',
                    'order_index': 2
                },
                {
                    'title': 'نظام التشفير المتقدم',
                    'description': 'نظام تشفير متقدم يدعم مجموعة واسعة من خوارزميات التشفير المتماثل وغير المتماثل والبعد الكمي، بالإضافة إلى اشتقاق المفاتيح والتجزئة. يوفر النظام أكثر من 20 خوارزمية تشفير ويدعم تقنية التشفير من طرف إلى طرف (End-to-End Encryption).',
                    'technologies': 'Python, Cryptography libraries (PyCryptodome, M2Crypto), Network protocols (TLS/SSL)',
                    'features': 'دعم خوارزميات تشفير متعددة، التشفير من طرف إلى طرف، اشتقاق المفاتيح، التجزئة الآمنة.',
                    'role': 'تطوير النظام بشكل كامل، بما في ذلك تصميم الخوارزميات، تنفيذها، واختبارها لضمان الأمان والفعالية.',
                    'order_index': 3
                },
                {
                    'title': 'منصة Django للمبرمجين',
                    'description': 'منصة ويب متكاملة مبنية باستخدام Django تقدم مجموعة واسعة من المزايا للمبرمجين، بما في ذلك إدارة المهام، أدوات العمل الجماعي، التواصل والمناقشات، مراقبة تغييرات الـ APIs، دعم المساعدين بالذكاء الاصطناعي.',
                    'technologies': 'Python, Django, HTML, CSS, JavaScript, PostgreSQL, MongoDB, REST APIs',
                    'features': 'إدارة المهام، أدوات العمل الجماعي، التواصل والمناقشات، مراقبة APIs، مساعدين AI، آخر التحديثات التقنية.',
                    'role': 'تصميم وتطوير الواجهة الخلفية والواجهة الأمامية للمنصة، وتكامل الخدمات الخارجية، وإدارة قواعد البيانات.',
                    'order_index': 4
                },
                {
                    'title': 'مشروع شات بوت RGA',
                    'description': 'شات بوت يعتمد على تقنية RGA (Retrieval-Augmented Generation) قادر على التعامل مع مختلف أنواع البيانات وتقديم استجابات دقيقة ومفيدة.',
                    'technologies': 'Python, Hugging Face Transformers, LangChain, Vector Databases (FAISS, Pinecone)',
                    'features': 'استرجاع معزز بالتوليد، معالجة أنواع متعددة من البيانات، استجابات دقيقة ومفيدة.',
                    'role': 'بناء وتدريب نموذج الشات بوت، وتكامل مصادر البيانات المتنوعة، وتحسين أداء الاستجابات.',
                    'order_index': 5
                },
                {
                    'title': 'مشروع تصنيف إشارات اليد (لترجمة إشارات البكم)',
                    'description': 'مشروع يهدف إلى تصنيف إشارات اليد لترجمة إشارات البكم، مما يسهل التواصل مع مجتمع الصم والبكم.',
                    'technologies': 'Python, OpenCV, TensorFlow/PyTorch, MediaPipe',
                    'features': 'تصنيف إشارات اليد في الوقت الفعلي، دعم إشارات متعددة، واجهة مستخدم سهلة.',
                    'role': 'جمع البيانات، تدريب نماذج التعلم العميق لتصنيف إشارات اليد، وتطوير واجهة المستخدم.',
                    'order_index': 6
                },
                {
                    'title': 'مكتبات إدارة مشاريع Django وتشفير قواعد البيانات',
                    'description': 'مجموعة من المكتبات التي تساعد في إدارة مشاريع Django من ناحية الواجهة الخلفية (Backend) والواجهة الأمامية (Frontend)، بالإضافة إلى مكتبة لتشفير قواعد بيانات Django.',
                    'technologies': 'Python, Django',
                    'features': 'إدارة مشاريع Django، تشفير قواعد البيانات، تسهيل التطوير.',
                    'role': 'تصميم وتطوير المكتبات، وتوفير حلول لإدارة المشاريع وتشفير البيانات.',
                    'order_index': 7
                },
                {
                    'title': 'مكتبة هياكل البيانات',
                    'description': 'مكتبة توفر جميع أشكال هياكل البيانات الشائعة.',
                    'technologies': 'Python',
                    'features': 'دعم هياكل البيانات المختلفة (قوائم، أشجار، رسوم بيانية، إلخ)، أداء محسّن.',
                    'role': 'تصميم وتنفيذ هياكل البيانات المختلفة، وكتابة الاختبارات لضمان صحتها وكفاءتها.',
                    'order_index': 8
                }
            ]
            
            for proj_data in projects_data:
                project = Project(**proj_data)
                db.session.add(project)
            print("✓ Projects added")
        
        if SkillCategory.query.count() == 0:
            skills_data = [
                {
                    'category_name': 'لغات البرمجة',
                    'skills': 'Python, Java, PHP, HTML, CSS, SQL, JavaScript',
                    'order_index': 0
                },
                {
                    'category_name': 'الذكاء الاصطناعي والتعلم الآلي',
                    'skills': 'PyTorch, TensorFlow, Hugging Face Transformers, AraBERT, NLTK, OpenCV, YOLO',
                    'order_index': 1
                },
                {
                    'category_name': 'تطوير الويب',
                    'skills': 'Django, Flask, Laravel, HTML, CSS, JavaScript, REST APIs',
                    'order_index': 2
                },
                {
                    'category_name': 'تطوير تطبيقات الموبايل',
                    'skills': 'Android (Java), Kivy',
                    'order_index': 3
                },
                {
                    'category_name': 'قواعد البيانات',
                    'skills': 'SQL (MySQL, PostgreSQL), NoSQL (MongoDB), Google Firebase',
                    'order_index': 4
                },
                {
                    'category_name': 'أدوات وتقنيات أخرى',
                    'skills': 'Git, Docker, REST APIs, التشفير (Cryptography)',
                    'order_index': 5
                }
            ]
            
            for skill_data in skills_data:
                skill = SkillCategory(**skill_data)
                db.session.add(skill)
            print("✓ Skills added")
        
        db.session.commit()
        print("\n✅ Database initialized successfully!")
        print("\nLogin credentials:")
        print("  Username: admin")
        print("  Password: admin123")

if __name__ == '__main__':
    init_database()
