# QUẢN LÝ ĐIỂM SINH VIÊN BẰNG STREAMLIT

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Cấu hình trang web
st.set_page_config(
    page_title="Quản lý điểm sinh viên",
    page_icon="📚",
    layout="wide"
)

#1. Tạo tiêu đề ứng dụng
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")
st.write("Bảng theo dõi kết quả học tập của 10 sinh viên.")

#2. Tạo dữ liệu sinh viên
data = {
    "Ho_ten": [
        "An", "Binh", "Chi", "Dung", "Ha",
        "Lan", "Minh", "Nam", "Phuc", "Trang"
    ],
    "Chuyen_can": [8, 9, 7, 9, 8, 7, 9, 8, 8, 10],
    "Giua_ky": [7, 8, 8, 9, 7, 6, 9, 8, 7, 9],
    "Cuoi_ky": [8, 9, 7, 8, 8, 7, 9, 7, 8, 10]
}

df = pd.DataFrame(data)

#3. Tính điểm tổng kết
df["Tong_ket"] = (
    0.2 * df["Chuyen_can"]
    + 0.3 * df["Giua_ky"]
    + 0.5 * df["Cuoi_ky"]
)

#4. Xếp loại sinh viên
def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

#5. Hiển thị bảng điểm
st.subheader("BẢNG ĐIỂM SINH VIÊN")

st.dataframe(
    df.rename(columns={
        "Ho_ten": "Họ tên",
        "Chuyen_can": "Chuyên cần",
        "Giua_ky": "Giữa kỳ",
        "Cuoi_ky": "Cuối kỳ",
        "Tong_ket": "Tổng kết",
        "Xep_loai": "Xếp loại"
    }),
    use_container_width=True,
    hide_index=True
)

#6. Thống kê kết quả học tập
st.subheader("THỐNG KÊ KẾT QUẢ HỌC TẬP")

diem_trung_binh = df["Tong_ket"].mean()
sinh_vien_cao_nhat = df.loc[df["Tong_ket"].idxmax()]
sinh_vien_thap_nhat = df.loc[df["Tong_ket"].idxmin()]
so_sinh_vien_dat = (df["Tong_ket"] >= 5).sum()

col1, col2, col3 = st.columns(3)

col1.metric(
    "Điểm trung bình lớp",
    round(diem_trung_binh, 2)
)

col2.metric(
    "Số sinh viên đạt",
    int(so_sinh_vien_dat)
)

col3.metric(
    "Tổng số sinh viên",
    len(df)
)

st.write(
    "Sinh viên có điểm cao nhất:",
    sinh_vien_cao_nhat["Ho_ten"],
    "-", sinh_vien_cao_nhat["Tong_ket"]
)

st.write(
    "Sinh viên có điểm thấp nhất:",
    sinh_vien_thap_nhat["Ho_ten"],
    "-", sinh_vien_thap_nhat["Tong_ket"]
)

#7. Tạo danh sách chọn sinh viên
st.subheader("TRA CỨU ĐIỂM SINH VIÊN")

ten_sinh_vien = st.selectbox(
    "Chọn sinh viên:",
    df["Ho_ten"]
)

sinh_vien = df[df["Ho_ten"] == ten_sinh_vien].iloc[0]

st.write("Thông tin kết quả học tập của:", ten_sinh_vien)

col1, col2, col3 = st.columns(3)

col1.metric("Chuyên cần", sinh_vien["Chuyen_can"])
col2.metric("Giữa kỳ", sinh_vien["Giua_ky"])
col3.metric("Cuối kỳ", sinh_vien["Cuoi_ky"])

col1, col2 = st.columns(2)

col1.metric("Điểm tổng kết", round(sinh_vien["Tong_ket"], 2))
col2.metric("Xếp loại", sinh_vien["Xep_loai"])

#8. Vẽ biểu đồ điểm tổng kết
st.subheader("BIỂU ĐỒ ĐIỂM TỔNG KẾT")

fig, ax = plt.subplots(figsize=(10, 5))

ax.bar(df["Ho_ten"], df["Tong_ket"])

ax.set_title("ĐIỂM TỔNG KẾT CỦA 10 SINH VIÊN")
ax.set_xlabel("Họ tên sinh viên")
ax.set_ylabel("Điểm tổng kết")
ax.set_ylim(0, 10)
ax.grid(axis="y", linestyle="--", alpha=0.5)

st.pyplot(fig)

#9. Thông tin người thực hiện
st.markdown("---")

st.caption("Người thực hiện: [PHAN THỊ CẨM VY] | MSSV: [051308012090]")

