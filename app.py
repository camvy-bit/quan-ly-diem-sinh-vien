
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Cau hinh trang web
st.set_page_config(
    page_title="Quan ly diem sinh vien",
    page_icon="📚",
    layout="wide"
)

# Tieu de
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")
st.write("Bảng theo dõi kết quả học tập của 10 sinh viên.")

# Du lieu sinh vien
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

# Tinh diem tong ket
df["Tong_ket"] = (
    0.2 * df["Chuyen_can"]
    + 0.3 * df["Giua_ky"]
    + 0.5 * df["Cuoi_ky"]
)

# Ham xep loai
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

# Thong ke
diem_tb = df["Tong_ket"].mean()
sv_cao_nhat = df.loc[df["Tong_ket"].idxmax()]
sv_thap_nhat = df.loc[df["Tong_ket"].idxmin()]
so_sv_dat = (df["Tong_ket"] >= 5).sum()

# Hien thi bang diem
st.subheader("1. BẢNG ĐIỂM SINH VIÊN")

bang_diem = df.rename(columns={
    "Ho_ten": "Họ tên",
    "Chuyen_can": "Chuyên cần",
    "Giua_ky": "Giữa kỳ",
    "Cuoi_ky": "Cuối kỳ",
    "Tong_ket": "Tổng kết",
    "Xep_loai": "Xếp loại"
})

st.dataframe(bang_diem, use_container_width=True, hide_index=True)

# Hien thi thong ke
st.subheader("2. THỐNG KÊ KẾT QUẢ")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Điểm trung bình", f"{diem_tb:.2f}")
col2.metric("Điểm cao nhất", f"{sv_cao_nhat['Tong_ket']:.1f}")
col3.metric("Điểm thấp nhất", f"{sv_thap_nhat['Tong_ket']:.1f}")
col4.metric("Số sinh viên đạt", f"{so_sv_dat}/10")

st.write(
    f"**Sinh viên có điểm cao nhất:** {sv_cao_nhat['Ho_ten']}"
)
st.write(
    f"**Sinh viên có điểm thấp nhất:** {sv_thap_nhat['Ho_ten']}"
)

# Chon sinh vien
st.subheader("3. TRA CỨU ĐIỂM SINH VIÊN")

ten_sv = st.selectbox(
    "Chọn sinh viên:",
    df["Ho_ten"]
)

sv = df[df["Ho_ten"] == ten_sv].iloc[0]

st.write(f"### Kết quả học tập: {ten_sv}")

col1, col2, col3 = st.columns(3)

col1.metric("Chuyên cần", f"{sv['Chuyen_can']:.1f}")
col2.metric("Giữa kỳ", f"{sv['Giua_ky']:.1f}")
col3.metric("Cuối kỳ", f"{sv['Cuoi_ky']:.1f}")

col1, col2 = st.columns(2)

col1.metric("Điểm tổng kết", f"{sv['Tong_ket']:.1f}")
col2.metric("Xếp loại", sv["Xep_loai"])

# Bieu do
st.subheader("4. BIỂU ĐỒ ĐIỂM TỔNG KẾT")

fig, ax = plt.subplots(figsize=(10, 5))

ax.barh(df["Ho_ten"], df["Tong_ket"])

ax.set_title("ĐIỂM TỔNG KẾT CỦA 10 SINH VIÊN")
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Họ tên sinh viên")
ax.set_xlim(0, 10)
ax.grid(axis="x", linestyle="--", alpha=0.5)

st.pyplot(fig)

# Thong tin nguoi tao
st.markdown("---")
st.caption("Người tạo: [PHAN THỊ CẨM VY] | MSSV: [051308012090]")
