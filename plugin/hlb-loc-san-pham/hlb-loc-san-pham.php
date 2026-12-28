<?php
/**
 * Plugin Name: HLB Lọc sản phẩm
 * Description: Sidebar theo công suất, bộ lọc giá, IP, góc chiếu và dòng thông số trên thẻ sản phẩm. Tắt plugin là website về như cũ.
 * Version: 1.0.0
 * Requires PHP: 7.0
 * Author: HLB
 *
 * CÁC FILE
 *   cai-dat.php   mức giá, tên hãng, tiêu đề khối: muốn đổi chữ hay mức giá thì sửa file này
 *   giao-dien.css màu sắc, cỡ chữ, khoảng cách
 *   dien-thoai.js khung lọc và nút "Xem thêm" trên điện thoại
 *
 * DỮ LIỆU: đọc từ các ô đang có của sản phẩm, không tạo bảng hay ô mới
 *   Giá           giá bán của WooCommerce
 *   IP            ô "Tiêu chuẩn" (tc)
 *   Quang thông   dòng "Quang thông" trong ô "Thông số kỹ thuật" (tskt)
 *   Góc chiếu     dòng "Góc mở" hoặc "Góc chiếu" trong ô "Thông số kỹ thuật" (tskt)
 */
if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

function hlb_cai_dat( $muc ) {
	static $cai_dat = null;
	if ( null === $cai_dat ) {
		$cai_dat = require __DIR__ . '/cai-dat.php';
	}
	return $cai_dat[ $muc ];
}

/** Chỉ chạy ở trang danh mục và trang Sản phẩm. */
function hlb_la_trang_loc() {
	return function_exists( 'is_shop' ) && ! is_search() && ( is_product_category() || is_shop() );
}


/* ==================== 1. ĐỌC DỮ LIỆU SẢN PHẨM ==================== */

/** Lấy IP, góc chiếu, quang thông của một sản phẩm. */
function hlb_doc_thong_so( $id ) {
	$ip  = '';
	$lm  = '';
	$goc = array();

	if ( preg_match( '/IP\s?(\d\d)/i', (string) get_post_meta( $id, 'tc', true ), $m ) ) {
		$ip = 'IP' . $m[1];
	}

	// Đọc từng dòng <tr> của bảng thông số: ô 1 là tên, ô 2 là giá trị.
	preg_match_all( '/<tr.*?<\/tr>/is', (string) get_post_meta( $id, 'tskt', true ), $cac_dong );
	foreach ( $cac_dong[0] as $dong ) {
		preg_match_all( '/<t[dh].*?<\/t[dh]>/is', $dong, $o );
		if ( count( $o[0] ) < 2 ) {
			continue;
		}
		$ten     = mb_strtolower( trim( html_entity_decode( wp_strip_all_tags( $o[0][0] ) ) ), 'UTF-8' );
		$gia_tri = html_entity_decode( wp_strip_all_tags( $o[0][1] ) );

		if ( 0 === strpos( $ten, 'quang thông' ) && '' === $lm ) {
			// Bỏ phần trong ngoặc, ví dụ "(3000K)", rồi lấy các số: "12000/13000" thành "12.000-13.000".
			preg_match_all( '/\d[\d.,]{2,}/', preg_replace( '/\(.*?\)/', '', $gia_tri ), $so );
			$so = array_map( 'intval', str_replace( array( '.', ',' ), '', $so[0] ) );
			if ( $so ) {
				$lm = number_format( min( $so ), 0, ',', '.' );
				if ( max( $so ) > min( $so ) ) {
					$lm .= '-' . number_format( max( $so ), 0, ',', '.' );
				}
			}
		}
		if ( 0 === strpos( $ten, 'góc' ) && ! $goc ) {
			preg_match_all( '/\d{2,3}/', $gia_tri, $so );
			$goc = array_values( array_unique( $so[0] ) );
		}
	}
	return array( 'ip' => $ip, 'goc' => $goc, 'lm' => $lm );
}

/**
 * Tất cả sản phẩm đang bán, dạng: id => ip, goc, lm, gia (mã khoảng giá), danh_muc.
 * Kết quả lưu tạm 1 giờ cho nhanh; sửa sản phẩm là được làm mới ngay.
 */
function hlb_tat_ca_san_pham() {
	static $ds = null;
	if ( null !== $ds ) {
		return $ds;
	}
	$luu = get_transient( 'hlb_san_pham' );
	if ( is_array( $luu ) ) {
		$ds = $luu;
	} else {
		$ds = array();
		foreach ( wc_get_products( array( 'status' => 'publish', 'visibility' => 'catalog', 'limit' => -1 ) ) as $sp ) {
			$ds[ $sp->get_id() ] = hlb_doc_thong_so( $sp->get_id() ) + array(
				'so_tien'  => (float) $sp->get_price(),
				'danh_muc' => $sp->get_category_ids(),
			);
		}
		set_transient( 'hlb_san_pham', $ds, HOUR_IN_SECONDS );
	}
	// Xếp giá vào khoảng ở đây để đổi mức giá trong cai-dat.php là có tác dụng ngay.
	foreach ( $ds as $id => $sp ) {
		$ds[ $id ]['gia'] = array();
		foreach ( hlb_cai_dat( 'gia' ) as $ma => $muc ) {
			if ( $sp['so_tien'] >= $muc[1] && $sp['so_tien'] < $muc[2] ) {
				$ds[ $id ]['gia'][] = $ma;
			}
		}
	}
	return $ds;
}

function hlb_lam_moi() {
	delete_transient( 'hlb_san_pham' );
}
add_action( 'woocommerce_update_product', 'hlb_lam_moi' );
add_action( 'acf/save_post', 'hlb_lam_moi', 99 );
add_action( 'save_post_product', 'hlb_lam_moi' );
add_action( 'trashed_post', 'hlb_lam_moi' );
add_action( 'untrashed_post', 'hlb_lam_moi' );
add_action( 'deleted_post', 'hlb_lam_moi' );
register_deactivation_hook( __FILE__, 'hlb_lam_moi' );

/** Sản phẩm trong một danh mục, gồm cả danh mục con. Số 0 là tất cả sản phẩm. */
function hlb_san_pham_trong( $id_danh_muc ) {
	if ( ! $id_danh_muc ) {
		return hlb_tat_ca_san_pham();
	}
	$cac_id = array_merge( array( $id_danh_muc ), get_term_children( $id_danh_muc, 'product_cat' ) );
	$ket_qua = array();
	foreach ( hlb_tat_ca_san_pham() as $id => $sp ) {
		if ( array_intersect( $sp['danh_muc'], $cac_id ) ) {
			$ket_qua[ $id ] = $sp;
		}
	}
	return $ket_qua;
}


/* ==================== 2. LỌC ==================== */

/** Các ô khách đang tích, đọc từ link: ?loc_gia[]=2-3&loc_ip[]=IP54&loc_goc[]=90 */
function hlb_dang_chon() {
	$chon = array();
	foreach ( array( 'gia', 'ip', 'goc' ) as $nhom ) {
		$chon[ $nhom ] = array();
		if ( isset( $_GET[ 'loc_' . $nhom ] ) ) {
			foreach ( (array) $_GET[ 'loc_' . $nhom ] as $gt ) {
				if ( is_string( $gt ) && preg_match( '/^[A-Z0-9-]{1,6}$/', $gt ) ) {
					$chon[ $nhom ][] = $gt;
				}
			}
		}
	}
	$chon['gia'] = array_values( array_intersect( $chon['gia'], array_keys( hlb_cai_dat( 'gia' ) ) ) );
	return $chon;
}

/** Cùng nhóm: khớp một ô là đủ (IP54 hoặc IP65). Khác nhóm: phải khớp hết. */
function hlb_khop( $sp, $chon, $bo_qua_nhom = '' ) {
	foreach ( $chon as $nhom => $cac_o ) {
		if ( $cac_o && $nhom !== $bo_qua_nhom && ! array_intersect( $cac_o, (array) $sp[ $nhom ] ) ) {
			return false;
		}
	}
	return true;
}

/** Báo WooCommerce chỉ lấy các sản phẩm khớp. */
function hlb_loc_danh_sach( $truy_van ) {
	$chon = hlb_dang_chon();
	if ( ! array_filter( $chon ) || is_search() ) {
		return;
	}
	$cac_id = array( 0 ); // Không có sản phẩm nào khớp thì hiện danh sách trống.
	foreach ( hlb_tat_ca_san_pham() as $id => $sp ) {
		if ( hlb_khop( $sp, $chon ) ) {
			$cac_id[] = $id;
		}
	}
	$truy_van->set( 'post__in', $cac_id );
}
add_action( 'woocommerce_product_query', 'hlb_loc_danh_sach' );


/* ==================== 3. CÁC KHỐI HIỂN THỊ ==================== */

/** Danh mục đang xem, và danh mục công suất chứa nó (trang "Philips 100W" thuộc "100W"). */
function hlb_vi_tri() {
	$dang_xem = is_product_category() ? get_queried_object() : null;
	$cong_suat = $dang_xem && $dang_xem->parent ? get_term( $dang_xem->parent, 'product_cat' ) : $dang_xem;
	return array( $dang_xem, $cong_suat );
}

/** Lưới nút công suất: tự lấy các danh mục cấp 1 có link kết thúc bằng số + "w" và đang có sản phẩm. */
function hlb_khoi_cong_suat() {
	list( , $cong_suat ) = hlb_vi_tri();
	$nut = array();
	foreach ( get_terms( array( 'taxonomy' => 'product_cat', 'parent' => 0, 'hide_empty' => false ) ) as $dm ) {
		if ( preg_match( '/-(\d+)w$/', $dm->slug, $m ) && hlb_san_pham_trong( $dm->term_id ) ) {
			$lop = $cong_suat && $cong_suat->term_id === $dm->term_id ? 'hlb-dang-xem' : '';
			$nut[ (int) $m[1] ] = '<a class="' . $lop . '" href="' . esc_url( get_term_link( $dm ) ) . '" title="' . esc_attr( $dm->name ) . '">' . $m[1] . 'W</a>';
		}
	}
	ksort( $nut );
	return implode( '', $nut );
}

/** Danh sách hãng có hàng ở công suất đang xem. */
function hlb_khoi_hang() {
	list( $dang_xem, $cong_suat ) = hlb_vi_tri();
	if ( ! $cong_suat ) {
		return '';
	}
	$html     = '';
	$cac_hang = get_terms( array( 'taxonomy' => 'product_cat', 'parent' => $cong_suat->term_id, 'hide_empty' => false ) );
	foreach ( hlb_cai_dat( 'hang' ) as $dau_link => $ten ) {
		foreach ( $cac_hang as $dm ) {
			$so = count( hlb_san_pham_trong( $dm->term_id ) );
			if ( $so && 0 === strpos( $dm->slug, $dau_link ) ) {
				$lop   = $dang_xem->term_id === $dm->term_id ? 'hlb-dang-xem' : '';
				$html .= '<a class="' . $lop . '" href="' . esc_url( get_term_link( $dm ) ) . '">' . esc_html( $ten ) . '<i>' . $so . '</i></a>';
			}
		}
	}
	if ( ! $html ) {
		return '';
	}
	if ( $dang_xem->term_id !== $cong_suat->term_id ) {
		$html = '<a href="' . esc_url( get_term_link( $cong_suat ) ) . '">Tất cả hãng<i>' . count( hlb_san_pham_trong( $cong_suat->term_id ) ) . '</i></a>' . $html;
	}
	$tieu_de = hlb_cai_dat( 'tieu_de' );
	$watt    = preg_match( '/-(\d+)w$/', $cong_suat->slug, $m ) ? ' (đèn ' . $m[1] . 'W)' : '';
	return '<section class="hlb-hang"><h4>' . esc_html( $tieu_de['hang'] . $watt ) . '</h4>' . $html . '</section>';
}

/** Các nhóm ô tích: giá, IP, góc chiếu. */
function hlb_khoi_loc() {
	list( $dang_xem ) = hlb_vi_tri();
	$cac_sp  = hlb_san_pham_trong( $dang_xem ? $dang_xem->term_id : 0 );
	$chon    = hlb_dang_chon();
	$tieu_de = hlb_cai_dat( 'tieu_de' );
	$muc_gia = hlb_cai_dat( 'gia' );
	$html    = '';

	foreach ( array( 'gia', 'ip', 'goc' ) as $nhom ) {
		$tong = array(); // Số sản phẩm của từng ô khi chưa lọc.
		$con  = array(); // Số còn lại sau khi áp dụng các nhóm khác.
		foreach ( $cac_sp as $sp ) {
			foreach ( array_filter( (array) $sp[ $nhom ] ) as $gt ) {
				$tong[ $gt ] = isset( $tong[ $gt ] ) ? $tong[ $gt ] + 1 : 1;
				$con[ $gt ]  = ( isset( $con[ $gt ] ) ? $con[ $gt ] : 0 ) + ( hlb_khop( $sp, $chon, $nhom ) ? 1 : 0 );
			}
		}
		// Ẩn nhóm mà tích ô nào cũng ra đủ sản phẩm, ví dụ cả danh mục đều IP40.
		if ( ! $tong || ( min( $tong ) === count( $cac_sp ) && ! $chon[ $nhom ] ) ) {
			continue;
		}
		ksort( $tong );
		$html .= '<section><h4>' . esc_html( $tieu_de[ $nhom ] ) . '</h4>';
		foreach ( $tong as $gt => $x ) {
			$ten = $gt;
			if ( 'gia' === $nhom ) {
				$ten = $muc_gia[ $gt ][0];
			} elseif ( 'goc' === $nhom ) {
				$ten = $gt . '°';
			}
			$tich  = in_array( (string) $gt, $chon[ $nhom ], true );
			$khoa  = ! $con[ $gt ] && ! $tich;
			$html .= '<label class="' . ( $khoa ? 'hlb-het' : '' ) . '"><input type="checkbox" name="loc_' . $nhom . '[]" value="' . esc_attr( $gt ) . '"'
				. ( $tich ? ' checked' : '' ) . ( $khoa ? ' disabled' : '' ) . '>' . esc_html( $ten ) . '<i>' . $con[ $gt ] . '</i></label>';
		}
		$html .= '</section>';
	}
	return $html;
}

/** Link danh mục đang xem, chưa lọc, giữ kiểu sắp xếp khách đã chọn. */
function hlb_link_goc() {
	list( $dang_xem ) = hlb_vi_tri();
	return $dang_xem ? get_term_link( $dang_xem ) : wc_get_page_permalink( 'shop' );
}
function hlb_sap_xep() {
	return isset( $_GET['orderby'] ) && is_string( $_GET['orderby'] ) ? sanitize_key( $_GET['orderby'] ) : '';
}
function hlb_nut_xoa_loc() {
	$link = hlb_sap_xep() ? add_query_arg( 'orderby', hlb_sap_xep(), hlb_link_goc() ) : hlb_link_goc();
	return '<a class="hlb-xoa" rel="nofollow" href="' . esc_url( $link ) . '">Xóa lọc</a>';
}
function hlb_mo_form( $lop ) {
	return '<form class="hlb-loc ' . $lop . '" method="get" action="' . esc_url( hlb_link_goc() ) . '">'
		. ( hlb_sap_xep() ? '<input type="hidden" name="orderby" value="' . esc_attr( hlb_sap_xep() ) . '">' : '' );
}


/* ==================== 4. ĐẶT VÀO TRANG ==================== */

/** Máy tính: thay menu "Danh mục sản phẩm" trong sidebar bằng khối mới. */
function hlb_thay_sidebar( $cai_dat_widget, $widget ) {
	if ( ! $cai_dat_widget || 'nav_menu' !== $widget->id_base || ! hlb_la_trang_loc() ) {
		return $cai_dat_widget;
	}
	$menu = wp_get_nav_menu_object( $cai_dat_widget['nav_menu'] );
	if ( ! $menu || hlb_cai_dat( 'menu' ) !== $menu->slug ) {
		return $cai_dat_widget;
	}
	$tieu_de = hlb_cai_dat( 'tieu_de' );
	?>
	<div class="widget hlb-sidebar">
		<?php echo hlb_mo_form( 'hlb-may-tinh' ); ?>
			<section><h4><?php echo esc_html( $tieu_de['cong_suat'] ); ?></h4><div class="hlb-luoi"><?php echo hlb_khoi_cong_suat(); ?></div></section>
			<?php echo hlb_khoi_hang() . hlb_khoi_loc(); ?>
			<?php if ( array_filter( hlb_dang_chon() ) ) { ?>
				<section><?php echo hlb_nut_xoa_loc(); ?></section>
			<?php } ?>
		</form>
	</div>
	<?php
	return false; // Không hiện menu cũ nữa.
}
add_filter( 'widget_display_callback', 'hlb_thay_sidebar', 20, 2 );

/** Điện thoại: hàng công suất, nút Bộ lọc, nút Sắp xếp ở đầu danh sách. */
function hlb_thanh_dien_thoai() {
	if ( ! hlb_la_trang_loc() ) {
		return;
	}
	$chon = hlb_dang_chon();
	$so   = count( $chon['gia'] ) + count( $chon['ip'] ) + count( $chon['goc'] );
	$kieu = apply_filters( 'woocommerce_catalog_orderby', array(
		'popularity' => '',
		'rating'     => 'Điểm đánh giá',
		'date'       => 'Mới nhất',
		'price'      => 'Giá thấp đến cao',
		'price-desc' => 'Giá cao xuống thấp',
	) );
	$dang = hlb_sap_xep() ? hlb_sap_xep() : get_option( 'woocommerce_default_catalog_orderby' );
	?>
	<div class="hlb-thanh">
		<div class="hlb-hang-cong-suat"><?php echo hlb_khoi_cong_suat(); ?></div>
		<div class="hlb-hai-nut">
			<?php if ( hlb_khoi_hang() . hlb_khoi_loc() ) { ?>
				<button type="button" class="hlb-nut-loc">Bộ lọc<?php echo $so ? ' (' . $so . ')' : ''; ?></button>
			<?php } ?>
			<form method="get" action="<?php echo esc_url( hlb_link_goc() ); ?>">
				<?php foreach ( $chon as $nhom => $cac_o ) { foreach ( $cac_o as $gt ) { ?>
					<input type="hidden" name="loc_<?php echo $nhom; ?>[]" value="<?php echo esc_attr( $gt ); ?>">
				<?php } } ?>
				<span>Sắp xếp</span>
				<select name="orderby" aria-label="Sắp xếp" onchange="this.form.submit()">
					<?php foreach ( $kieu as $ma => $ten ) { ?>
						<option value="<?php echo esc_attr( $ma ); ?>"<?php selected( $ma, $dang ); ?>><?php echo esc_html( $ten ); ?></option>
					<?php } ?>
				</select>
			</form>
		</div>
	</div>
	<?php
}
add_action( 'woocommerce_before_shop_loop', 'hlb_thanh_dien_thoai', 40 );
add_action( 'woocommerce_no_products_found', 'hlb_thanh_dien_thoai', 5 );

/** Điện thoại: khung lọc, ẩn cho tới khi khách bấm "Bộ lọc". */
function hlb_khung_dien_thoai() {
	if ( ! hlb_la_trang_loc() || '' === hlb_khoi_hang() . hlb_khoi_loc() ) {
		return;
	}
	list( $dang_xem ) = hlb_vi_tri();
	$rut_gon = array(); // Để điện thoại tự đếm "Xem ... sản phẩm" ngay khi khách tích ô.
	foreach ( hlb_san_pham_trong( $dang_xem ? $dang_xem->term_id : 0 ) as $sp ) {
		$rut_gon[] = array( 'gia' => $sp['gia'], 'ip' => array( $sp['ip'] ), 'goc' => $sp['goc'] );
	}
	?>
	<div class="hlb-khung" hidden data-san-pham="<?php echo esc_attr( wp_json_encode( $rut_gon ) ); ?>">
		<div class="hlb-nen"></div>
		<div class="hlb-hop" role="dialog" aria-modal="true" aria-label="Bộ lọc">
			<div class="hlb-dau">Bộ lọc<button type="button" class="hlb-dong" aria-label="Đóng">&times;</button></div>
			<?php echo hlb_mo_form( 'hlb-dien-thoai' ); ?>
				<div class="hlb-cuon"><?php echo hlb_khoi_hang() . hlb_khoi_loc(); ?></div>
				<div class="hlb-cuoi"><?php echo hlb_nut_xoa_loc(); ?><button type="submit">Xem sản phẩm</button></div>
			</form>
		</div>
	</div>
	<?php
}
add_action( 'wp_footer', 'hlb_khung_dien_thoai', 5 );

/** Thẻ sản phẩm: thêm dòng "13.000 lm, IP54" dưới giá, chỉ ở danh sách của trang danh mục. */
function hlb_them_thong_so( $gia_html, $sp ) {
	if ( is_admin() || ! hlb_la_trang_loc() || ! in_the_loop() || ! is_main_query() || get_the_ID() !== $sp->get_id() ) {
		return $gia_html;
	}
	$tat_ca = hlb_tat_ca_san_pham();
	if ( empty( $tat_ca[ $sp->get_id() ] ) ) {
		return $gia_html;
	}
	$ts    = $tat_ca[ $sp->get_id() ];
	$dong  = $ts['lm'] ? '<b>' . esc_html( $ts['lm'] ) . ' lm</b>' : '';
	$dong .= $ts['ip'] ? '<b>' . esc_html( $ts['ip'] ) . '</b>' : '';
	return $dong ? $gia_html . '<span class="hlb-thong-so">' . $dong . '</span>' : $gia_html;
}
add_filter( 'woocommerce_get_price_html', 'hlb_them_thong_so', 99, 2 );

/** Đổi tên lựa chọn sắp xếp "Test". */
function hlb_ten_sap_xep( $kieu ) {
	if ( isset( $kieu['popularity'] ) ) {
		$kieu['popularity'] = hlb_cai_dat( 'ten_pho_bien' );
	}
	return $kieu;
}
add_filter( 'woocommerce_catalog_orderby', 'hlb_ten_sap_xep', 99 );

/** Nạp CSS, JS. Số cuối là thời điểm sửa file, nên sửa xong khách thấy bản mới ngay. */
function hlb_nap_file() {
	wp_enqueue_style( 'hlb-loc', plugins_url( 'giao-dien.css', __FILE__ ), array(), filemtime( __DIR__ . '/giao-dien.css' ) );
	wp_enqueue_script( 'hlb-loc', plugins_url( 'dien-thoai.js', __FILE__ ), array(), filemtime( __DIR__ . '/dien-thoai.js' ), true );
}
add_action( 'wp_enqueue_scripts', 'hlb_nap_file', 20 );
