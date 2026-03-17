import streamlit as st

st.set_page_config(
    page_title="Giới thiệu BIM trong Xây dựng",
    page_icon="🏗️",
    layout="wide",
)


def main():
    st.title("Giới thiệu BIM trong các ngành xây dựng")
    st.markdown(
        """
**BIM (Building Information Modeling)** là phương pháp quản lý thông tin công trình
dựa trên mô hình số 3D tích hợp dữ liệu kỹ thuật, tiến độ, khối lượng, chi phí và vận hành.

Trang web này giúp bạn:
- Hiểu **BIM là gì** và lợi ích tổng quát.
- Xem **cách áp dụng BIM** cho từng ngành:
  - Xây dựng Cầu đường
  - Xây dựng Thủy lợi – Thủy điện
  - Xây dựng Dân dụng
  - Xây dựng Hạ tầng kỹ thuật
- Nắm được **công cụ, phần mềm thường dùng** và **nên dùng BIM khi nào** để đạt hiệu quả cao nhất.
"""
    )

    # Sidebar điều hướng
    st.sidebar.title("Mục lục")
    page = st.sidebar.radio(
        "Đi tới",
        (
            "Tổng quan BIM",
            "BIM trong Xây dựng Cầu đường",
            "BIM trong Xây dựng Thủy lợi – Thủy điện",
            "BIM trong Xây dựng Dân dụng",
            "BIM trong Xây dựng Hạ tầng",
            "Khi nào nên dùng BIM?",
        ),
    )

    if page == "Tổng quan BIM":
        page_overview()
    elif page == "BIM trong Xây dựng Cầu đường":
        page_cau_duong()
    elif page == "BIM trong Xây dựng Thủy lợi – Thủy điện":
        page_thuy_loi()
    elif page == "BIM trong Xây dựng Dân dụng":
        page_dan_dung()
    elif page == "BIM trong Xây dựng Hạ tầng":
        page_ha_tang()
    else:
        page_when_use()


def page_overview():
    st.header("1. Tổng quan về BIM")

    st.subheader("1.1. Khái niệm")
    st.markdown(
        """
**BIM (Building Information Modeling)** không chỉ là mô hình 3D, mà là **một phương pháp
quản lý thông tin** trong suốt vòng đời công trình:

- Từ **giai đoạn ý tưởng – thiết kế – thi công – vận hành – bảo trì – tháo dỡ**.
- Mỗi phần tử (dầm, cột, mố trụ, kênh, cống, nhà, đường ống,…) đều có **thuộc tính thông tin**:
  vật liệu, kích thước, mã hiệu, khối lượng, đơn giá, nhà sản xuất, lịch sử bảo trì…
"""
    )

    st.subheader("1.2. Lợi ích chung của BIM")
    col1, col2 = st.columns(2)
    with col1:
        st.markdown(
            """
**Đối với chủ đầu tư**
- Nhìn rõ phương án qua mô hình 3D/4D.
- Giảm thay đổi trong quá trình thi công.
- Dễ kiểm soát **tiến độ – chi phí – chất lượng**.

**Đối với tư vấn thiết kế**
- Phát hiện xung đột (clash) sớm giữa kiến trúc – kết cấu – MEP.
- Tự động hóa bóc tách khối lượng.
- Trích xuất bản vẽ nhanh, nhất quán.
"""
        )
    with col2:
        st.markdown(
            """
**Đối với nhà thầu**
- Lập biện pháp thi công trực quan (mô phỏng 4D).
- Giảm lỗi thi công nhờ mô hình chi tiết.
- Lập kế hoạch vật tư, nhân lực tối ưu.

**Đối với vận hành – bảo trì**
- Có “hồ sơ công trình số” đầy đủ.
- Quản lý bảo trì theo từng hạng mục.
- Hỗ trợ cải tạo/nâng cấp trong tương lai.
"""
        )

    st.subheader("1.3. Các mức độ ứng dụng BIM (Level of Use)")
    st.markdown(
        """
- **Mức cơ bản**: sử dụng mô hình 3D thay bản vẽ 2D, hỗ trợ minh họa, kiểm tra va chạm đơn giản.
- **Mức trung bình**: liên kết mô hình với **khối lượng, dự toán, tiến độ (4D, 5D)**.
- **Mức nâng cao**: tích hợp BIM với **quản lý tài sản (FM), IoT, Digital Twin**.
"""
    )


def page_cau_duong():
    st.header("2. BIM trong Xây dựng Cầu đường")

    st.subheader("2.1. Đặc thù ngành Cầu đường")
    st.markdown(
        """
- Công trình **dài, trải rộng**, chịu nhiều điều kiện địa hình – địa chất.
- Nhiều hạng mục: nền đường, mặt đường, cống, cầu, hầm, nút giao, hệ thống thoát nước, ATGT…
- Liên quan nhiều giai đoạn **quy hoạch – thiết kế kỹ thuật – thiết kế tổ chức thi công – khai thác**.
"""
    )

    st.subheader("2.2. Ứng dụng BIM cụ thể")
    st.markdown(
        """
- **Mô phỏng tuyến 3D**: địa hình, bình đồ, trắc dọc, trắc ngang, các công trình trên tuyến.
- **Thiết kế cầu bằng BIM**: mô hình hóa dầm, trụ, mố, móng, cáp dự ứng lực, hệ giàn giáo, ván khuôn.
- **Clash detection** giữa cầu – đường – thoát nước – hạ tầng kỹ thuật khác.
- **4D BIM**: mô phỏng trình tự thi công cầu, dầm đúc hẫng cân bằng, lao lắp dầm, thi công mặt cầu.
- **5D BIM**: liên kết khối lượng mô hình với dự toán, kế hoạch chi phí.
"""
    )

    st.subheader("2.3. Công cụ thường dùng")
    st.markdown(
        """
- Thiết kế – mô hình: **Autodesk Civil 3D, Revit, InfraWorks, Allplan Bridge, Bentley OpenRoads/ OpenBridge**.
- Phối hợp mô hình & clash: **Navisworks, Solibri, BIMcollab**.
- Quản lý dữ liệu & phối hợp nhóm: **BIM 360 / ACC, Trimble Connect, ProjectWise,…**
"""
    )

    st.subheader("2.4. Nên dùng BIM khi nào trong Cầu đường?")
    st.markdown(
        """
- **Dự án quy mô trung bình trở lên**: đường cao tốc, cầu lớn, nút giao khác mức, hầm đường bộ.
- Khi **yêu cầu nhiều phương án thiết kế** (tuyến, hình học cầu, kiến trúc cầu).
- Khi cần **phối hợp nhiều bên** (địa chất, thủy văn, kết cấu, kiến trúc cảnh quan).
- Khi chủ đầu tư hoặc cơ quan quản lý **yêu cầu mô phỏng 3D/4D để thẩm định**.
"""
    )


def page_thuy_loi():
    st.header("3. BIM trong Xây dựng Thủy lợi – Thủy điện")

    st.subheader("3.1. Đặc thù công trình Thủy lợi – Thủy điện")
    st.markdown(
        """
- Công trình liên quan **dòng chảy, mực nước, địa hình, địa chất, môi trường**.
- Nhiều hạng mục phức tạp: đập, tràn xả lũ, cống lấy nước, nhà máy, kênh dẫn, hầm, đường ống áp lực…
- Yêu cầu cao về **an toàn công trình, an toàn đập, vận hành hồ chứa**.
"""
    )

    st.subheader("3.2. Ứng dụng BIM cụ thể")
    st.markdown(
        """
- **Mô hình 3D công trình đập, nhà máy, kênh, hầm** để kiểm tra bố trí không gian.
- **Kiểm tra xung đột** giữa kết cấu bê tông, MEP, đường ống áp lực, cáp điện, thiết bị cơ điện.
- Kết hợp với **mô hình thủy lực/thủy văn** (mô phỏng dòng chảy, mực nước) để đánh giá phương án.
- Hỗ trợ lập **kế hoạch thi công** trong điều kiện phức tạp (dẫn dòng thi công, chia giai đoạn).
- Tạo **hồ sơ BIM phục vụ vận hành, bảo trì** (thông tin thiết bị, cửa van, hệ thống quan trắc…).
"""
    )

    st.subheader("3.3. Công cụ thường dùng")
    st.markdown(
        """
- Thiết kế – mô hình: **Revit, Civil 3D, Allplan, Tekla Structures** (cho các hạng mục bê tông, thép).
- Phân tích chuyên ngành: **HEC-RAS, MIKE, Plaxis,…** (liên kết dữ liệu với BIM ở mức tham chiếu).
- Phối hợp mô hình & clash: **Navisworks, Solibri,…**
"""
    )

    st.subheader("3.4. Nên dùng BIM khi nào trong Thủy lợi – Thủy điện?")
    st.markdown(
        """
- Dự án **đập lớn, thủy điện vừa và lớn, hệ thống kênh/ hầm phức tạp**.
- Khi cần **kiểm soát chặt chẽ an toàn, trình tự thi công và vận hành**.
- Khi có **nhiều thiết bị cơ điện, MEP, đường ống** cần phối hợp trong không gian chật hẹp.
"""
    )


def page_dan_dung():
    st.header("4. BIM trong Xây dựng Dân dụng")

    st.subheader("4.1. Đặc thù công trình dân dụng")
    st.markdown(
        """
- Quy mô đa dạng: nhà ở, chung cư, văn phòng, bệnh viện, trường học, trung tâm thương mại…
- Nhiều bộ môn: **Kiến trúc – Kết cấu – Cơ điện (MEP) – Nội thất – Cảnh quan**.
- Yêu cầu cao về **thẩm mỹ, công năng, tiện nghi, tiết kiệm năng lượng**.
"""
    )

    st.subheader("4.2. Ứng dụng BIM cụ thể")
    st.markdown(
        """
- **Mô hình kiến trúc – kết cấu – MEP 3D** đầy đủ, hỗ trợ phối hợp tránh xung đột (ống, máng cáp, dầm, cột,…).
- **Trích xuất bản vẽ 2D** tự động từ mô hình (mặt bằng, mặt cắt, mặt đứng, chi tiết).
- Liên kết BIM với **dự toán (5D), mô phỏng năng lượng, chiếu sáng, thông gió**.
- Sử dụng BIM trong **thi công nội thất, hoàn thiện**, kiểm soát vật liệu, khối lượng, tiến độ.
- Tạo **mô hình As-built** phục vụ quản lý vận hành tòa nhà (BIM-FM).
"""
    )

    st.subheader("4.3. Công cụ thường dùng")
    st.markdown(
        """
- Mô hình & thiết kế: **Revit, ArchiCAD, Allplan, Tekla Structures**.
- Phối hợp mô hình & clash: **Navisworks, Solibri, BIM Track,…**
- Mô phỏng năng lượng & tiện nghi: **IES VE, DesignBuilder, Insight,…**
"""
    )

    st.subheader("4.4. Nên dùng BIM khi nào trong Dân dụng?")
    st.markdown(
        """
- Công trình **vừa và lớn**, có nhiều hệ thống MEP phức tạp: bệnh viện, trung tâm thương mại, cao tầng.
- Khi cần **phối hợp nhiều đơn vị thiết kế – thi công – nhà thầu phụ**.
- Khi chủ đầu tư có **nhu cầu quản lý vận hành chuyên nghiệp** sau này.
"""
    )


def page_ha_tang():
    st.header("5. BIM trong Xây dựng Hạ tầng")

    st.subheader("5.1. Hạ tầng bao gồm những gì?")
    st.markdown(
        """
- Hạ tầng kỹ thuật đô thị: **cấp nước, thoát nước, cấp điện, viễn thông, chiếu sáng, cây xanh, giao thông nội bộ,…**
- Các công trình hạ tầng khu công nghiệp, khu đô thị, bến bãi, cảng, sân bay (phần ngoài nhà).
"""
    )

    st.subheader("5.2. Ứng dụng BIM cụ thể")
    st.markdown(
        """
- **Mô hình tổng thể hạ tầng đô thị/khu vực** giúp nhìn rõ sự chồng chéo của các tuyến ống, cáp, mương.
- Kiểm tra **cao độ, độ dốc, giao cắt** giữa ống nước, cáp điện, cáp viễn thông, cống thoát nước.
- Hỗ trợ quy hoạch, **phân kỳ đầu tư**, đánh giá khả năng đấu nối hạ tầng.
- Liên kết với GIS để quản lý **tài sản hạ tầng** theo không gian.
"""
    )

    st.subheader("5.3. Công cụ thường dùng")
    st.markdown(
        """
- Mô hình & thiết kế: **Civil 3D, Revit, InfraWorks, OpenRoads, OpenUtilities,…**
- Quản lý bản đồ & dữ liệu: **ArcGIS, QGIS** (kết hợp dữ liệu BIM/GIS).
"""
    )

    st.subheader("5.4. Nên dùng BIM khi nào trong Hạ tầng?")
    st.markdown(
        """
- Dự án **cải tạo hạ tầng đô thị**, có nhiều tuyến ống cũ và mới chồng chéo.
- Khi cần **quy hoạch hạ tầng dài hạn**, nhiều giai đoạn, nhiều chủ đầu tư tham gia.
- Khi yêu cầu **giảm đào lấp lặp lại, hạn chế xung đột giữa các ngành hạ tầng**.
"""
    )


def page_when_use():
    st.header("6. Nên sử dụng BIM khi nào để đạt hiệu quả cao nhất?")

    st.subheader("6.1. Theo giai đoạn dự án")
    st.markdown(
        """
- **Giai đoạn ý tưởng – quy hoạch sơ bộ**
  - Dùng BIM/ mô hình 3D để **trình bày ý tưởng** với chủ đầu tư, cơ quan quản lý.
  - Đánh giá nhanh **khối lượng sơ bộ, chi phí tương đối, tác động cảnh quan**.

- **Giai đoạn thiết kế cơ sở/thiết kế kỹ thuật**
  - Bắt đầu **mô hình hóa chi tiết hơn**, đủ để:
    - Kiểm tra xung đột giữa các bộ môn.
    - Liên kết với dự toán, tiến độ sơ bộ.

- **Giai đoạn thiết kế bản vẽ thi công (BVTC)**
  - Đây là giai đoạn **hiệu quả nhất** để áp dụng BIM:
    - Mô hình chi tiết, đủ thông tin để bóc tách khối lượng chính xác.
    - Hỗ trợ nhà thầu lập biện pháp và kế hoạch thi công.

- **Giai đoạn thi công**
  - Sử dụng mô hình BIM để:
    - Hỗ trợ **lập biện pháp thi công, an toàn, tiến độ 4D**.
    - Cập nhật thay đổi hiện trường (as-built).

- **Giai đoạn vận hành – bảo trì**
  - Nếu có mô hình BIM được cập nhật as-built:
    - Quản lý thiết bị, lịch bảo trì, tình trạng công trình.
    - Hỗ trợ sửa chữa, cải tạo sau này.
"""
    )

    st.subheader("6.2. Theo quy mô và mức độ phức tạp")
    st.markdown(
        """
- **Dự án nhỏ, đơn giản**
  - Có thể dùng BIM ở mức **mô hình 3D đơn giản**, hỗ trợ minh họa, kiểm soát khối lượng cơ bản.

- **Dự án trung bình đến lớn**
  - Nên áp dụng **BIM toàn diện hơn**:
    - Mô hình đa bộ môn (Kiến trúc – Kết cấu – MEP – Hạ tầng).
    - Liên kết khối lượng – giá – tiến độ.

- **Dự án rất lớn, nhiều bên tham gia, yêu cầu vận hành lâu dài**
  - Nên xem BIM như **hạ tầng thông tin cốt lõi**:
    - Kết nối với hệ thống quản lý tài sản, quản lý vận hành (CMMS, CAFM).
    - Có thể phát triển lên **Digital Twin** trong tương lai.
"""
    )

    st.subheader("6.3. Điều kiện để ứng dụng BIM hiệu quả")
    st.markdown(
        """
- **Con người**
  - Đội ngũ được đào tạo: hiểu BIM là **quy trình + dữ liệu**, không chỉ là phần mềm.
  - Có **BIM Manager / BIM Coordinator** để điều phối.

- **Quy trình**
  - Có **quy định, tiêu chuẩn BIM** nội bộ, EIR/BEP rõ ràng.
  - Thống nhất về **mã hóa đối tượng, cấu trúc mô hình, cách chia gói thầu**.

- **Công nghệ**
  - Phần mềm phù hợp với **từng ngành** (Cầu đường, Thủy lợi – Thủy điện, Dân dụng, Hạ tầng).
  - Hệ thống lưu trữ, chia sẻ mô hình: **CDE – Common Data Environment**.
"""
    )

    st.info(
        "Tóm lại: BIM phát huy hiệu quả cao nhất khi được áp dụng **sớm, có kế hoạch, "
        "đồng bộ giữa con người – quy trình – công nghệ**, và được coi là nền tảng "
        "quản lý thông tin xuyên suốt vòng đời dự án."
    )


if __name__ == "__main__":
    main()

