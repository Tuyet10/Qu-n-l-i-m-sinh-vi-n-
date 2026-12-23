import streamlit as st
import pandas as pd

st.set_page_config(page_title="Quản lý điểm sinh viên", layout="wide")

# 1. Tạo dữ liệu
data = {
    "Ho_ten": ["An", "Binh", "Chi", "Dung", "Ha", "Lan", "Minh", "Nam", "Phuc", "Trang"],
    "Chuyen_can": [9, 8.5, 7, 9.5, 8, 6.5, 9, 7.5, 8, 9.5],
    "Giua_ky": [8, 7.5, 8, 8.5, 7, 6, 8.5, 7, 8, 9],
    "Cuoi_ky": [8.5, 9, 8, 9, 7.5, 7, 8, 8, 7.5, 9.5]
}

df = pd.DataFrame(data)

# 2. Tính điểm tổng kết
df["Tong_ket"] = (
    0.2 * df["Chuyen_can"]
    + 0.3 * df["Giua_ky"]
    + 0.5 * df["Cuoi_ky"]
).round(2)

# 3. Xếp loại
def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7:
        return "Khá"
    elif diem >= 5:
        return "Trung bình"
    else:
        return "Yếu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

# 4. Tiêu đề
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

# 5. Bảng điểm
st.subheader("Bảng điểm sinh viên")

bang = df.rename(columns={
    "Ho_ten": "Họ tên",
    "Chuyen_can": "Chuyên cần",
    "Giua_ky": "Giữa kỳ",
    "Cuoi_ky": "Cuối kỳ",
    "Tong_ket": "Tổng kết",
    "Xep_loai": "Xếp loại"
})

st.dataframe(bang, use_container_width=True, hide_index=True)

# 6. Thống kê
st.subheader("Thống kê")

cao = df.loc[df["Tong_ket"].idxmax()]
thap = df.loc[df["Tong_ket"].idxmin()]

c1, c2, c3, c4 = st.columns(4)

c1.metric("Điểm trung bình", round(df["Tong_ket"].mean(), 2))
c2.metric("Điểm cao nhất", cao["Tong_ket"], cao["Ho_ten"])
c3.metric("Điểm thấp nhất", thap["Tong_ket"], thap["Ho_ten"])
c4.metric("Số sinh viên đạt", int((df["Tong_ket"] >= 5).sum()))

# 7. Chọn sinh viên
st.subheader("Tra cứu điểm sinh viên")

ten = st.selectbox("Chọn sinh viên", df["Ho_ten"])
sv = df[df["Ho_ten"] == ten].iloc[0]

a, b, c, d, e = st.columns(5)

a.metric("Chuyên cần", sv["Chuyen_can"])
b.metric("Giữa kỳ", sv["Giua_ky"])
c.metric("Cuối kỳ", sv["Cuoi_ky"])
d.metric("Tổng kết", sv["Tong_ket"])
e.metric("Xếp loại", sv["Xep_loai"])

# 8. Biểu đồ
st.subheader("Biểu đồ điểm tổng kết")

bieu_do = df.set_index("Ho_ten")[["Tong_ket"]]
st.bar_chart(bieu_do)

# 9. Thông tin người thực hiện
st.divider()
st.caption("Người thực hiện: lê yến vy | MSSV: 082308010997")
