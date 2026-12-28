<?php
/**
 * Plugin Name: HLB Giao diện
 * Description: Lớp giao diện bóng, có chiều sâu cho website, giữ màu xanh và bố cục cũ. Lúc mới cài chỉ quản trị viên thấy; bật cho khách ở Giao diện, HLB Giao diện. Tắt plugin là website về như cũ.
 * Version: 1.0.0
 * Requires PHP: 7.0
 * Author: HLB
 *
 * CÁC FILE
 *   cai-dat.php    chữ trên banner, cam kết, dự án, số điện thoại: muốn đổi nội dung thì sửa file này
 *   giao-dien.css  màu, bóng đổ, cỡ chữ
 *   font/          phông Roboto, đặt sẵn trên website, không tải từ nơi khác
 *
 * CÁCH CHẠY
 *   Plugin không sửa file theme. Sản phẩm, banner, menu, tin, đối tác vẫn quản lý trong wp-admin như cũ.
 *   Trang chủ: chèn thêm khối vào mã theme in ra. Không tìm thấy chỗ chèn thì bỏ qua, trang vẫn hiện bình thường.
 */
if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

function hlbgd_cai_dat( $muc ) {
	static $cai_dat = null;
	if ( null === $cai_dat ) {
		$cai_dat = require __DIR__ . '/cai-dat.php';
	}
	return $cai_dat[ $muc ];
}


/* ==================== 1. AI THẤY GIAO DIỆN MỚI ==================== */

/** Mã trong link xem thử, để mở trên điện thoại mà không cần đăng nhập. */
function hlbgd_ma_xem_thu() {
	return substr( wp_hash( 'hlbgd-xem-thu' ), 0, 16 );
}

/** Đã bật cho khách, hoặc là quản trị viên, hoặc mở bằng link xem thử. */
function hlbgd_dang_bat() {
	static $bat = null;
	if ( null === $bat ) {
		$ma = isset( $_COOKIE['hlbgd_xem'] ) && is_string( $_COOKIE['hlbgd_xem'] ) ? $_COOKIE['hlbgd_xem'] : '';
		if ( isset( $_GET['hlb_xem'] ) && is_string( $_GET['hlb_xem'] ) ) {
			$ma = $_GET['hlb_xem'];
		}
		$bat = '1' === get_option( 'hlbgd_bat' ) || current_user_can( 'manage_options' ) || hash_equals( hlbgd_ma_xem_thu(), $ma );
	}
	return $bat;
}

/** Mở link xem thử: nhớ trong 1 ngày để bấm sang trang khác vẫn thấy giao diện mới. */
function hlbgd_nho_xem_thu() {
	if ( isset( $_GET['hlb_xem'] ) && is_string( $_GET['hlb_xem'] ) && hash_equals( hlbgd_ma_xem_thu(), $_GET['hlb_xem'] ) ) {
		setcookie( 'hlbgd_xem', hlbgd_ma_xem_thu(), time() + DAY_IN_SECONDS, '/', '', is_ssl(), true );
	}
	// Chưa bật cho khách mà đang xem bản mới: không cho bộ nhớ đệm giữ trang này rồi đưa cho khách.
	if ( '1' !== get_option( 'hlbgd_bat' ) && hlbgd_dang_bat() ) {
		if ( ! defined( 'DONOTCACHEPAGE' ) ) {
			define( 'DONOTCACHEPAGE', true );
		}
		nocache_headers();
	}
}
add_action( 'template_redirect', 'hlbgd_nho_xem_thu', 1 );

/** Trang bật, tắt: wp-admin, Giao diện, HLB Giao diện. */
function hlbgd_menu() {
	add_theme_page( 'HLB Giao diện', 'HLB Giao diện', 'manage_options', 'hlb-giao-dien', 'hlbgd_trang_cai_dat' );
}
add_action( 'admin_menu', 'hlbgd_menu' );

function hlbgd_trang_cai_dat() {
	if ( isset( $_POST['hlbgd_bat'] ) && current_user_can( 'manage_options' ) && check_admin_referer( 'hlbgd' ) ) {
		update_option( 'hlbgd_bat', '1' === $_POST['hlbgd_bat'] ? '1' : '0' );
		echo '<div class="notice notice-success"><p>Đã lưu.</p></div>';
	}
	$bat  = '1' === get_option( 'hlbgd_bat' );
	$link = add_query_arg( 'hlb_xem', hlbgd_ma_xem_thu(), home_url( '/' ) );
	?>
	<div class="wrap">
		<h1>HLB Giao diện</h1>
		<p style="font-size:15px">Trạng thái: <strong><?php echo $bat ? 'khách đang thấy giao diện mới' : 'chỉ quản trị viên thấy giao diện mới, khách thấy giao diện cũ'; ?></strong></p>
		<p>Link xem thử trên điện thoại (có tác dụng 1 ngày trên máy đã mở):<br>
			<input type="text" class="large-text" readonly onclick="this.select()" value="<?php echo esc_attr( $link ); ?>"></p>
		<form method="post">
			<?php wp_nonce_field( 'hlbgd' ); ?>
			<button class="button button-primary button-hero" name="hlbgd_bat" value="<?php echo $bat ? '0' : '1'; ?>"><?php echo $bat ? 'Tắt, cho khách thấy giao diện cũ' : 'Bật cho khách'; ?></button>
		</form>
	</div>
	<?php
}


/* ==================== 2. NẠP CSS ==================== */

function hlbgd_nap_file() {
	if ( hlbgd_dang_bat() ) {
		wp_enqueue_style( 'hlb-giao-dien', plugins_url( 'giao-dien.css', __FILE__ ), array(), filemtime( __DIR__ . '/giao-dien.css' ) );
	}
}
add_action( 'wp_enqueue_scripts', 'hlbgd_nap_file', 30 );

function hlbgd_lop_body( $lop ) {
	if ( hlbgd_dang_bat() ) {
		$lop[] = 'hlbgd';
	}
	return $lop;
}
add_filter( 'body_class', 'hlbgd_lop_body' );


/* ==================== 3. CÁC KHỐI THÊM VÀO TRANG CHỦ ==================== */

function hlbgd_bieu_tuong( $ten ) {
	$net = array(
		'goi'  => '<path d="M5 3h4l2 5-2.5 1.5a11 11 0 0 0 6 6L16 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 5a2 2 0 0 1 2-2z"/>',
		'chat' => '<path d="M4 4h16v12H10l-5 4v-4H4z"/>',
		'ban-ve' => '<path d="M3 21h18V9L12 3 3 9zM3 14h18M12 14v7"/>',
		'hop'  => '<path d="m12 3 8 4.5v9L12 21l-8-4.5v-9zM4 7.5l8 4.5 8-4.5M12 12v9"/>',
		'doi'  => '<path d="M4 11a8 8 0 0 1 14-4l2 2M20 4v5h-5M20 13a8 8 0 0 1-14 4l-2-2M4 20v-5h5"/>',
		'xe'   => '<path d="M2 6h12v11H2zM14 10h4l4 4v3h-8z"/><circle cx="7" cy="18" r="2"/><circle cx="17.5" cy="18" r="2"/>',
	);
	return '<svg viewBox="0 0 24 24" aria-hidden="true">' . $net[ $ten ] . '</svg>';
}

/** Chữ và đèn nổi bật đặt đè lên ảnh banner đang có. Giá, ảnh đèn lấy từ sản phẩm nên tự cập nhật. */
function hlbgd_banner() {
	$b    = hlbgd_cai_dat( 'banner' );
	$html = '<div class="hlbgd-banner"><div class="hlbgd-chu"><p class="hlbgd-to">' . esc_html( $b['tieu_de'] ) . '</p><p>' . str_replace( 'B-series', '<span style="white-space:nowrap">B-series</span>', esc_html( $b['mo_ta'] ) ) . '</p>'
		. '<a class="hlbgd-nut hlbgd-cam" href="' . esc_url( home_url( $b['nut_1'][1] ) ) . '">' . esc_html( $b['nut_1'][0] ) . '</a>'
		. '<a class="hlbgd-nut hlbgd-trang" href="' . esc_url( home_url( $b['nut_2'][1] ) ) . '">' . esc_html( $b['nut_2'][0] ) . '</a></div>';

	$bai = get_page_by_path( $b['den_noi_bat'], OBJECT, 'product' );
	$sp  = $bai && 'publish' === $bai->post_status ? wc_get_product( $bai->ID ) : null;
	if ( $sp && $sp->get_image_id() && $sp->get_price() ) {
		$html .= '<a class="hlbgd-dia" href="' . esc_url( $sp->get_permalink() ) . '"><span>' . wp_get_attachment_image( $sp->get_image_id(), 'medium', false, array( 'alt' => $sp->get_name() ) ) . '</span>'
			. '<b><small>' . esc_html( $b['ten_den'] ) . '</small>' . wc_price( $sp->get_price() ) . '</b></a>';
	}
	return $html . '</div>';
}

/** Hàng nút công suất, chỉ hiện trên điện thoại. */
function hlbgd_hang_cong_suat() {
	$nut = array();
	foreach ( get_terms( array( 'taxonomy' => 'product_cat', 'parent' => 0, 'hide_empty' => true ) ) as $dm ) {
		if ( preg_match( '/-(\d+)w$/', $dm->slug, $m ) ) {
			$nut[ (int) $m[1] ] = '<a href="' . esc_url( get_term_link( $dm ) ) . '" title="' . esc_attr( $dm->name ) . '">' . $m[1] . 'W</a>';
		}
	}
	ksort( $nut );
	return $nut ? '<div class="hlbgd-cong-suat">' . implode( '', $nut ) . '</div>' : '';
}

function hlbgd_cam_ket() {
	$html = '';
	foreach ( hlbgd_cai_dat( 'cam_ket' ) as $c ) {
		$html .= '<div><i>' . hlbgd_bieu_tuong( $c[0] ) . '</i><p><b>' . esc_html( $c[1] ) . '</b><span>' . esc_html( $c[2] ) . '</span></p></div>';
	}
	return '<div class="container"><div class="hlbgd-cam-ket">' . $html . '</div></div>';
}

/** Link các hãng cạnh tiêu đề khối, chỉ hãng đang có sản phẩm. */
function hlbgd_link_hang( $dm ) {
	$html = '';
	$con  = get_terms( array( 'taxonomy' => 'product_cat', 'parent' => $dm->term_id, 'hide_empty' => true ) );
	foreach ( hlbgd_cai_dat( 'hang' ) as $dau_link => $ten ) {
		foreach ( $con as $hang ) {
			if ( 0 === strpos( $hang->slug, $dau_link ) ) {
				$html .= '<a href="' . esc_url( get_term_link( $hang ) ) . '">' . esc_html( $ten ) . '</a>';
			}
		}
	}
	return $html ? '<div class="hlbgd-hang">' . $html . '</div>' : '';
}

/** Bốn dự án trong cai-dat.php. Thiếu bài hoặc ảnh thì bỏ dự án đó. */
function hlbgd_du_an() {
	$html = '';
	foreach ( hlbgd_cai_dat( 'du_an' ) as $d ) {
		$bai = get_page_by_path( $d[0], OBJECT, 'post' );
		if ( ! $bai || 'publish' !== $bai->post_status ) {
			continue;
		}
		$anh = get_the_post_thumbnail_url( $bai, 'large' );
		if ( ! $anh && preg_match( '/<img[^>]+src="([^"]+)"/', $bai->post_content, $m ) ) {
			$anh = $m[1];
		}
		if ( $anh ) {
			$html .= '<a href="' . esc_url( get_permalink( $bai ) ) . '"><img src="' . esc_url( $anh ) . '" alt="' . esc_attr( get_the_title( $bai ) ) . '" loading="lazy"><p>' . esc_html( $d[1] ) . '<span>' . esc_html( $d[2] ) . '</span></p></a>';
		}
	}
	return $html;
}

/** Thẻ sản phẩm trang chủ: thêm quang thông và IP, đọc qua plugin HLB Lọc sản phẩm. Plugin đó tắt thì không thêm. */
function hlbgd_them_thong_so( $trang, $tat_ca ) {
	global $wpdb;
	$mau = '~(<h3 class="title">\s*<a href="[^"]*/([a-z0-9-]+)/"[^>]*>[^<]*</a>\s*</h3>\s*)(<div class="price">)~';
	if ( ! $tat_ca || ! preg_match_all( $mau, $trang, $thay ) ) {
		return $trang;
	}
	$slug = array_values( array_unique( $thay[2] ) );
	$cho  = implode( ',', array_fill( 0, count( $slug ), '%s' ) );
	$id   = array();
	foreach ( $wpdb->get_results( $wpdb->prepare( "SELECT ID, post_name FROM $wpdb->posts WHERE post_type = 'product' AND post_status = 'publish' AND post_name IN ($cho)", $slug ) ) as $dong ) {
		$id[ $dong->post_name ] = (int) $dong->ID;
	}
	$moi = preg_replace_callback( $mau, function ( $khop ) use ( $id, $tat_ca ) {
		$ts   = isset( $id[ $khop[2] ], $tat_ca[ $id[ $khop[2] ] ] ) ? $tat_ca[ $id[ $khop[2] ] ] : array( 'lm' => '', 'ip' => '' );
		$dong = ( $ts['lm'] ? '<b>' . esc_html( $ts['lm'] ) . ' lm</b>' : '' ) . ( $ts['ip'] ? '<b>' . esc_html( $ts['ip'] ) . '</b>' : '' );
		return $khop[1] . ( $dong ? '<div class="hlbgd-thong-so">' . $dong . '</div>' : '' ) . $khop[3];
	}, $trang );
	return null === $moi ? $trang : $moi;
}

/** Chèn các khối vào mã trang chủ do theme in ra. */
function hlbgd_sua_trang_chu( $trang ) {
	$chen = function ( $moc, $moi ) use ( &$trang ) {
		$vt = strpos( $trang, $moc );
		if ( false !== $vt && $moi ) {
			$trang = substr_replace( $trang, $moi, $vt, strlen( $moc ) );
		}
	};
	$khoi = $GLOBALS['hlbgd_khoi'];

	$chen( '<div class="slider-home">', $khoi['banner'] . '<div class="slider-home">' );
	$chen( '<div class="product-home clearfix">', $khoi['cong_suat'] . $khoi['cam_ket'] . '<div class="product-home clearfix">' );

	$moi = preg_replace_callback( '~<h2><a href="([^"]*/(den-led-nha-xuong-\d+w)/)"[^>]*>[^<]*</a></h2>~', function ( $khop ) use ( $khoi ) {
		return isset( $khoi['hang'][ $khop[2] ] ) ? $khop[0] . $khoi['hang'][ $khop[2] ] : $khop[0];
	}, $trang );
	if ( null !== $moi ) {
		$trang = $moi;
	}

	// Khối dự án: thay phần ruột, giữ tiêu đề và link "Xem tất cả".
	$dau  = strpos( $trang, '<div class="product-col-2">' );
	$cuoi = false === $dau ? false : strpos( $trang, '<div class="news-home', $dau );
	if ( $khoi['du_an'] && $cuoi ) {
		$trang = substr( $trang, 0, $dau ) . '<div class="hlbgd-du-an">' . $khoi['du_an'] . '</div></div></div>' . substr( $trang, $cuoi );
	}
	return hlbgd_them_thong_so( $trang, $khoi['thong_so'] );
}

/** Dựng sẵn các khối trước khi trang in ra, rồi mới bắt đầu giữ mã trang. */
function hlbgd_bat_dau() {
	if ( ! hlbgd_dang_bat() || ! is_front_page() || is_paged() || is_feed() || ! function_exists( 'wc_get_product' ) ) {
		return;
	}
	$hang = array();
	foreach ( get_terms( array( 'taxonomy' => 'product_cat', 'parent' => 0, 'hide_empty' => true ) ) as $dm ) {
		$hang[ $dm->slug ] = hlbgd_link_hang( $dm );
	}
	$GLOBALS['hlbgd_khoi'] = array(
		'banner'    => hlbgd_banner(),
		'cong_suat' => hlbgd_hang_cong_suat(),
		'cam_ket'   => hlbgd_cam_ket(),
		'hang'      => $hang,
		'du_an'     => hlbgd_du_an(),
		'thong_so'  => function_exists( 'hlb_tat_ca_san_pham' ) ? hlb_tat_ca_san_pham() : array(),
	);
	ob_start( 'hlbgd_sua_trang_chu' );
}
add_action( 'template_redirect', 'hlbgd_bat_dau', 99 );


/* ==================== 4. THANH LIÊN HỆ TRÊN ĐIỆN THOẠI ==================== */

function hlbgd_thanh_lien_he() {
	if ( ! hlbgd_dang_bat() ) {
		return;
	}
	$l = hlbgd_cai_dat( 'lien_he' );
	echo '<div class="hlbgd-thanh"><a class="hlbgd-nut hlbgd-xanh" href="tel:' . esc_attr( $l['goi'] ) . '">' . hlbgd_bieu_tuong( 'goi' ) . 'Gọi</a>'
		. '<a class="hlbgd-nut hlbgd-trang" href="' . esc_url( 'https://zalo.me/' . $l['zalo'] ) . '" target="_blank" rel="nofollow noopener">' . hlbgd_bieu_tuong( 'chat' ) . 'Zalo</a>'
		. '<a class="hlbgd-nut hlbgd-cam" href="' . esc_url( home_url( $l['bao_gia'] ) ) . '">Nhận báo giá</a></div>';
}
add_action( 'wp_footer', 'hlbgd_thanh_lien_he', 5 );
