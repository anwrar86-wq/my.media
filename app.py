import streamlit as st
from PIL import Image, ImageOps
from textblob import TextBlob
import io

# إعداد الصفحة
st.set_page_config(page_title="مشروع معالجة الوسائط المتعددة", layout="wide")

# العنوان الرئيسي
st.title("🚀 تطبيق معالجة الوسائط المتعددة (Text, Image, Audio, Video)")
st.markdown("---")

# القائمة الجانبية للتنقل
st.sidebar.title("التنقل بين الأقسام")
choice = st.sidebar.radio("اختر القسم:", ["النصوص (Text)", "الصور (Image)", "الصوت (Audio)", "الفيديو (Video)"])

# 1. قسم النصوص
if choice == "النصوص (Text)":
    st.header("📝 قسم معالجة النصوص")
    text_input = st.text_area("أدخل النص هنا:", placeholder="اكتب شيئاً...")
    
    if text_input:
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.subheader("إحصائيات")
            st.write(f"عدد الكلمات: {len(text_input.split())}")
            st.write(f"عدد الحروف: {len(text_input)}")
            
        with col2:
            st.subheader("تحليل المشاعر (English Only)")
            blob = TextBlob(text_input)
            sentiment = blob.sentiment.polarity
            if sentiment > 0:
                st.success(f"إيجابي ({sentiment:.2f})")
            elif sentiment < 0:
                st.error(f"سلبي ({sentiment:.2f})")
            else:
                st.info("محايد")
                
        with col3:
            st.subheader("تحويل الحالة")
            if st.button("تحويل إلى أحرف كبيرة"):
                st.code(text_input.upper())
            if st.button("تحويل إلى أحرف صغيرة"):
                st.code(text_input.lower())

# 2. قسم الصور
elif choice == "الصور (Image)":
    st.header("🖼️ قسم معالجة الصور")
    image_file = st.file_uploader("ارفع صورة (jpg, png, jpeg):", type=["jpg", "png", "jpeg"])
    
    if image_file:
        img = Image.open(image_file)
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("الصورة الأصلية")
            st.image(img, use_container_width=True)
            
        with col2:
            st.subheader("تعديلات سريعة")
            task = st.selectbox("اختر التعديل:", ["لا يوجد", "أبيض وأسود (Grayscale)", "عكس الألوان (Invert)", "تغيير الحجم"])
            
            if task == "أبيض وأسود (Grayscale)":
                gray_img = ImageOps.grayscale(img)
                st.image(gray_img, use_container_width=True)
            elif task == "عكس الألوان (Invert)":
                # التأكد من أن الصورة RGB قبل العكس
                if img.mode == 'RGBA':
                    img = img.convert('RGB')
                inverted_img = ImageOps.invert(img)
                st.image(inverted_img, use_container_width=True)
            elif task == "تغيير الحجم":
                width = st.slider("العرض", 100, 2000, img.width)
                height = st.slider("الطول", 100, 2000, img.height)
                resized_img = img.resize((width, height))
                st.image(resized_img, use_container_width=True)

# 3. قسم الصوت
elif choice == "الصوت (Audio)":
    st.header("🎵 قسم تشغيل الصوت")
    audio_file = st.file_uploader("ارفع ملف صوتي (mp3, wav):", type=["mp3", "wav"])
    
    if audio_file:
        st.audio(audio_file, format='audio/mp3')
        st.success(f"تم تحميل الملف: {audio_file.name}")
        st.info("يمكنك الاستماع إلى الملف الصوتي والتحكم في مستوى الصوت من المشغل أعلاه.")

# 4. قسم الفيديو
elif choice == "الفيديو (Video)":
    st.header("🎥 قسم تشغيل الفيديو")
    video_file = st.file_uploader("ارفع ملف فيديو (mp4, mov):", type=["mp4", "mov"])
    
    if video_file:
        st.video(video_file)
        st.success(f"تم تحميل الفيديو: {video_file.name}")
        st.info("استخدم مشغل الفيديو أعلاه للعرض والتحكم.")

# تذييل الصفحة
st.markdown("---")
st.markdown("تم التطوير بواسطة Manus 🤖")
