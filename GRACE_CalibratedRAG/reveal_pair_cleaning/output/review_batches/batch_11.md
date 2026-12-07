# ReVeal Stage 1 Candidates — Batch 11/23 (n=35)

Review every pair strictly on actual code diff (`vulnerable_id` -> `patched_id`).

## reveal_clean_8263_10618
- **IDs**: `reveal:train:8263` -> `reveal:train:10618` | **func**: `authenticate_nss_2_3` | **project**: `debian` | **sim**: 0.8989 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (bounds_check)
```diff
--- reveal:train:8263
+++ reveal:train:10618
@@ -1,9 +1,13 @@
 static int authenticate_nss_2_3 ( struct crypto_instance * instance , unsigned char * buf , int * buf_len ) {
  if ( hash_to_nss [ instance -> crypto_hash_type ] ) {
  unsigned char tmp_hash [ hash_len [ instance -> crypto_hash_type ] ] ;
  int datalen = * buf_len - hash_len [ instance -> crypto_hash_type ] ;
+ if ( * buf_len <= hash_len [ instance -> crypto_hash_type ] ) {
+ log_printf ( instance -> log_level_security , "Received message is too short... ignoring" ) ;
+ return - 1 ;
+ }
  if ( calculate_nss_hash ( instance , buf , datalen , tmp_hash ) < 0 ) {
  return - 1 ;
  }
  if ( memcmp ( tmp_hash , buf + datalen , hash_len [ instance -> crypto_hash_type ] ) != 0 ) {
  log_printf ( instance -> log_level_error , "Digest does not match" ) ;
```

## reveal_clean_8300_5950
- **IDs**: `reveal:train:8300` -> `reveal:train:5950` | **func**: `ipvideo_decode_block_opcode_0x8` | **project**: `debian` | **sim**: 0.9956 | **n_edits**: 1 | **sig_changed**: True | **old_acc**: False (argument_changed)
- **before_sig**: `static int ipvideo_decode_block_opcode_0x8 ( IpvideoContext * s )`
- **after_sig**: `static int ipvideo_decode_block_opcode_0x8 ( IpvideoContext * s , AVFrame * frame )`
```diff
--- reveal:train:8300
+++ reveal:train:5950
@@ -1,6 +1,6 @@
-static int ipvideo_decode_block_opcode_0x8 ( IpvideoContext * s ) {
+static int ipvideo_decode_block_opcode_0x8 ( IpvideoContext * s , AVFrame * frame ) {
  int x , y ;
  unsigned char P [ 4 ] ;
  unsigned int flags = 0 ;
  P [ 0 ] = bytestream2_get_byte ( & s -> stream_ptr ) ;
  P [ 1 ] = bytestream2_get_byte ( & s -> stream_ptr ) ;
```

## reveal_clean_8327_17855
- **IDs**: `reveal:train:8327` -> `reveal:train:17855` | **func**: `libopenjpeg_decode_frame` | **project**: `debian` | **sim**: 0.973 | **n_edits**: 5 | **sig_changed**: False | **old_acc**: False (call_removed)
```diff
--- reveal:train:8327
+++ reveal:train:17855
@@ -1,10 +1,13 @@
 static int libopenjpeg_decode_frame ( AVCodecContext * avctx , void * data , int * got_frame , AVPacket * avpkt ) {
  uint8_t * buf = avpkt -> data ;
  int buf_size = avpkt -> size ;
  LibOpenJPEGContext * ctx = avctx -> priv_data ;
- AVFrame * picture = & ctx -> image , * output = data ;
+ ThreadFrame frame = {
+ . f = data }
+ ;
+ AVFrame * picture = data ;
  const AVPixFmtDescriptor * desc ;
  opj_dinfo_t * dec ;
  opj_cio_t * stream ;
  opj_image_t * image ;
  int width , height , ret = - 1 ;
@@ -60,12 +63,11 @@
  goto done ;
  }
  for ( i = 0 ;
  i < image -> numcomps ;
  i ++ ) if ( image -> comps [ i ] . prec > avctx -> bits_per_raw_sample ) avctx -> bits_per_raw_sample = image -> comps [ i ] . prec ;
- if ( picture -> data [ 0 ] ) ff_thread_release_buffer ( avctx , picture ) ;
- if ( ff_thread_get_buffer ( avctx , picture ) < 0 ) {
+ if ( ff_thread_get_buffer ( avctx , & frame , 0 ) < 0 ) {
  av_log ( avctx , AV_LOG_ERROR , "ff_thread_get_buffer() failed\n" ) ;
  goto done ;
  }
  ctx -> dec_params . cp_limit_decoding = NO_LIMITATION ;
  opj_setup_decoder ( dec , & ctx -> dec_params ) ;
@@ -108,11 +110,10 @@
  }
  break ;
  default : av_log ( avctx , AV_LOG_ERROR , "unsupported pixel size %d\n" , pixel_size ) ;
  goto done ;
  }
- * output = ctx -> image ;
  * got_frame = 1 ;
  ret = buf_size ;
  done : opj_image_destroy ( image ) ;
  opj_destroy_decompress ( dec ) ;
  return ret ;
```

## reveal_clean_8344_3375
- **IDs**: `reveal:train:8344` -> `reveal:train:3375` | **func**: `key_reject_and_link` | **project**: `debian` | **sim**: 0.9927 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (condition_strengthened)
```diff
--- reveal:train:8344
+++ reveal:train:3375
@@ -24,9 +24,9 @@
  ret = 0 ;
  if ( keyring && link_ret == 0 ) __key_link ( key , & edit ) ;
  if ( authkey ) key_revoke ( authkey ) ;
  }
  mutex_unlock ( & key_construction_mutex ) ;
- if ( keyring ) __key_link_end ( keyring , & key -> index_key , edit ) ;
+ if ( keyring && link_ret == 0 ) __key_link_end ( keyring , & key -> index_key , edit ) ;
  if ( awaken ) wake_up_bit ( & key -> flags , KEY_FLAG_USER_CONSTRUCT ) ;
  return ret == 0 ? link_ret : ret ;
  }
```

## reveal_clean_8349_2469
- **IDs**: `reveal:train:8349` -> `reveal:train:2469` | **func**: `update_state` | **project**: `chrome` | **sim**: 0.993 | **n_edits**: 5 | **sig_changed**: False | **old_acc**: False (statement_added)
```diff
--- reveal:train:8349
+++ reveal:train:2469
@@ -5,26 +5,27 @@
  MACROBLOCK * const x = & cpi -> mb ;
  MACROBLOCKD * const xd = & x -> e_mbd ;
  struct macroblock_plane * const p = x -> plane ;
  struct macroblockd_plane * const pd = xd -> plane ;
  MODE_INFO * mi = & ctx -> mic ;
- MB_MODE_INFO * const mbmi = & xd -> mi [ 0 ] -> mbmi ;
- MODE_INFO * mi_addr = xd -> mi [ 0 ] ;
+ MB_MODE_INFO * const mbmi = & xd -> mi [ 0 ] . src_mi -> mbmi ;
+ MODE_INFO * mi_addr = & xd -> mi [ 0 ] ;
  const struct segmentation * const seg = & cm -> seg ;
  const int mis = cm -> mi_stride ;
  const int mi_width = num_8x8_blocks_wide_lookup [ bsize ] ;
  const int mi_height = num_8x8_blocks_high_lookup [ bsize ] ;
  int max_plane ;
  assert ( mi -> mbmi . sb_type == bsize ) ;
  * mi_addr = * mi ;
+ mi_addr -> src_mi = mi_addr ;
  if ( seg -> enabled && output_enabled ) {
  if ( cpi -> oxcf . aq_mode == COMPLEXITY_AQ ) {
  const uint8_t * const map = seg -> update_map ? cpi -> segmentation_map : cm -> last_frame_seg_map ;
  mi_addr -> mbmi . segment_id = vp9_get_segment_id ( cm , map , bsize , mi_row , mi_col ) ;
  }
  if ( cpi -> oxcf . aq_mode == CYCLIC_REFRESH_AQ ) {
- vp9_cyclic_refresh_update_segment ( cpi , & xd -> mi [ 0 ] -> mbmi , mi_row , mi_col , bsize , 1 ) ;
+ vp9_cyclic_refresh_update_segment ( cpi , & xd -> mi [ 0 ] . src_mi -> mbmi , mi_row , mi_col , bsize , 1 ) ;
  }
  }
  max_plane = is_inter_block ( mbmi ) ? MAX_MB_PLANE : 1 ;
  for ( i = 0 ;
  i < max_plane ;
@@ -45,11 +46,11 @@
  for ( y = 0 ;
  y < mi_height ;
  y ++ ) for ( x_idx = 0 ;
  x_idx < mi_width ;
  x_idx ++ ) if ( ( xd -> mb_to_right_edge >> ( 3 + MI_SIZE_LOG2 ) ) + mi_width > x_idx && ( xd -> mb_to_bottom_edge >> ( 3 + MI_SIZE_LOG2 ) ) + mi_height > y ) {
- xd -> mi [ x_idx + y * mis ] = mi_addr ;
+ xd -> mi [ x_idx + y * mis ] . src_mi = mi_addr ;
  }
  if ( cpi -> oxcf . aq_mode ) vp9_init_plane_quantizers ( cpi , x ) ;
  if ( bsize < BLOCK_32X32 ) {
  if ( bsize < BLOCK_16X16 ) ctx -> tx_rd_diff [ ALLOW_16X16 ] = ctx -> tx_rd_diff [ ALLOW_8X8 ] ;
  ctx -> tx_rd_diff [ ALLOW_32X32 ] = ctx -> tx_rd_diff [ ALLOW_16X16 ] ;
```

## reveal_clean_8350_7485
- **IDs**: `reveal:train:8350` -> `reveal:train:7485` | **func**: `_LMBCSToUnicodeWithOffsets` | **project**: `chrome` | **sim**: 0.999 | **n_edits**: 1 | **sig_changed**: True | **old_acc**: False (qualifier_added)
- **before_sig**: `static void _LMBCSToUnicodeWithOffsets ( UConverterToUnicodeArgs * args , UErrorCode * err )`
- **after_sig**: `static void U_CALLCONV _LMBCSToUnicodeWithOffsets ( UConverterToUnicodeArgs * args , UErrorCode * err )`
```diff
--- reveal:train:8350
+++ reveal:train:7485
@@ -1,6 +1,6 @@
-static void _LMBCSToUnicodeWithOffsets ( UConverterToUnicodeArgs * args , UErrorCode * err ) {
+static void U_CALLCONV _LMBCSToUnicodeWithOffsets ( UConverterToUnicodeArgs * args , UErrorCode * err ) {
  char LMBCS [ ULMBCS_CHARSIZE_MAX ] ;
  UChar uniChar ;
  const char * saveSource ;
  const char * pStartLMBCS = args -> source ;
  const char * errSource = NULL ;
```

## reveal_clean_8440_5623
- **IDs**: `reveal:train:8440` -> `reveal:train:5623` | **func**: `dissect_mac_fdd_fach` | **project**: `debian` | **sim**: 0.9886 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (null_check)
```diff
--- reveal:train:8440
+++ reveal:train:5623
@@ -37,10 +37,14 @@
  PROTO_ITEM_SET_GENERATED ( channel_type ) ;
  next_tvb = tvb_new_subset_remaining ( tvb , 1 ) ;
  call_dissector_with_data ( rlc_ccch_handle , next_tvb , pinfo , tree , data ) ;
  break ;
  case TCTF_DCCH_DTCH_FACH_FDD : c_t = tvb_get_bits8 ( tvb , bitoffs - 4 , 4 ) ;
+ if ( c_t == 15 ) {
+ expert_add_info ( pinfo , NULL , & ei_mac_reserved_c_t ) ;
+ break ;
+ }
  rlcinf -> mode [ fpinf -> cur_tb ] = lchId_rlc_map [ c_t + 1 ] ;
  macinf -> content [ fpinf -> cur_tb ] = lchId_type_table [ c_t + 1 ] ;
  switch ( macinf -> content [ fpinf -> cur_tb ] ) {
  case MAC_CONTENT_DCCH : proto_item_append_text ( ti , " (DCCH)" ) ;
  channel_type = proto_tree_add_uint ( fach_tree , hf_mac_channel , tvb , 0 , 0 , MAC_DCCH ) ;
```

## reveal_clean_8443_3672
- **IDs**: `reveal:train:8443` -> `reveal:train:3672` | **func**: `inject_user` | **project**: `debian` | **sim**: 0.953 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:8443
+++ reveal:train:3672
@@ -1,8 +1,8 @@
 static void inject_user ( void ) {
  size_t len ;
- len = strescape ( ( char * ) injectbuf , ( char * ) injectbuf ) ;
+ len = strescape ( ( char * ) injectbuf , ( char * ) injectbuf , strlen ( injectbuf ) + 1 ) ;
  if ( wdg_c1 -> flags & WDG_OBJ_FOCUSED ) {
  user_inject ( injectbuf , len , curr_conn , 1 ) ;
  }
  else if ( wdg_c2 -> flags & WDG_OBJ_FOCUSED ) {
  user_inject ( injectbuf , len , curr_conn , 2 ) ;
```

## reveal_clean_8477_1954
- **IDs**: `reveal:train:8477` -> `reveal:train:1954` | **func**: `vc1_mc_4mv_chroma` | **project**: `debian` | **sim**: 0.9974 | **n_edits**: 4 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:8477
+++ reveal:train:1954
@@ -20,12 +20,12 @@
  }
  if ( ! v -> field_mode || ( v -> field_mode && ! v -> numref ) ) {
  valid_count = get_chroma_mv ( mvx , mvy , intra , 0 , & tx , & ty ) ;
  chroma_ref_type = v -> reffield ;
  if ( ! valid_count ) {
- s -> current_picture . f . motion_val [ 1 ] [ s -> block_index [ 0 ] + v -> blocks_off ] [ 0 ] = 0 ;
- s -> current_picture . f . motion_val [ 1 ] [ s -> block_index [ 0 ] + v -> blocks_off ] [ 1 ] = 0 ;
+ s -> current_picture . motion_val [ 1 ] [ s -> block_index [ 0 ] + v -> blocks_off ] [ 0 ] = 0 ;
+ s -> current_picture . motion_val [ 1 ] [ s -> block_index [ 0 ] + v -> blocks_off ] [ 1 ] = 0 ;
  v -> luma_mv [ s -> mb_x ] [ 0 ] = v -> luma_mv [ s -> mb_x ] [ 1 ] = 0 ;
  return ;
  / o need to do MC for intra blocks }
  }
  else {
@@ -33,12 +33,12 @@
  if ( mv_f [ 0 ] + mv_f [ 1 ] + mv_f [ 2 ] + mv_f [ 3 ] > 2 ) dominant = 1 ;
  valid_count = get_chroma_mv ( mvx , mvy , mv_f , dominant , & tx , & ty ) ;
  if ( dominant ) chroma_ref_type = ! v -> cur_field_type ;
  }
  if ( v -> field_mode && chroma_ref_type == 1 && v -> cur_field_type == 1 && ! v -> s . last_picture . f . data [ 0 ] ) return ;
- s -> current_picture . f . motion_val [ 1 ] [ s -> block_index [ 0 ] + v -> blocks_off ] [ 0 ] = tx ;
- s -> current_picture . f . motion_val [ 1 ] [ s -> block_index [ 0 ] + v -> blocks_off ] [ 1 ] = ty ;
+ s -> current_picture . motion_val [ 1 ] [ s -> block_index [ 0 ] + v -> blocks_off ] [ 0 ] = tx ;
+ s -> current_picture . motion_val [ 1 ] [ s -> block_index [ 0 ] + v -> blocks_off ] [ 1 ] = ty ;
  uvmx = ( tx + ( ( tx & 3 ) == 3 ) ) >> 1 ;
  uvmy = ( ty + ( ( ty & 3 ) == 3 ) ) >> 1 ;
  v -> luma_mv [ s -> mb_x ] [ 0 ] = uvmx ;
  v -> luma_mv [ s -> mb_x ] [ 1 ] = uvmy ;
  if ( v -> fastuvmc ) {
```

## reveal_clean_8495_1580
- **IDs**: `reveal:train:8495` -> `reveal:train:1580` | **func**: `vc1_decode_p_mb_intfi` | **project**: `debian` | **sim**: 0.9953 | **n_edits**: 6 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:8495
+++ reveal:train:1580
@@ -16,15 +16,15 @@
  int idx_mbmode = 0 ;
  mquant = v -> pq ;
  idx_mbmode = get_vlc2 ( gb , v -> mbmode_vlc -> table , VC1_IF_MBMODE_VLC_BITS , 2 ) ;
  if ( idx_mbmode <= 1 ) {
  s -> mb_intra = v -> is_intra [ s -> mb_x ] = 1 ;
- s -> current_picture . f . motion_val [ 1 ] [ s -> block_index [ 0 ] + v -> blocks_off ] [ 0 ] = 0 ;
- s -> current_picture . f . motion_val [ 1 ] [ s -> block_index [ 0 ] + v -> blocks_off ] [ 1 ] = 0 ;
- s -> current_picture . f . mb_type [ mb_pos + v -> mb_off ] = MB_TYPE_INTRA ;
+ s -> current_picture . motion_val [ 1 ] [ s -> block_index [ 0 ] + v -> blocks_off ] [ 0 ] = 0 ;
+ s -> current_picture . motion_val [ 1 ] [ s -> block_index [ 0 ] + v -> blocks_off ] [ 1 ] = 0 ;
+ s -> current_picture . mb_type [ mb_pos + v -> mb_off ] = MB_TYPE_INTRA ;
  GET_MQUANT ( ) ;
- s -> current_picture . f . qscale_table [ mb_pos ] = mquant ;
+ s -> current_picture . qscale_table [ mb_pos ] = mquant ;
  s -> y_dc_scale = s -> y_dc_scale_table [ mquant ] ;
  s -> c_dc_scale = s -> c_dc_scale_table [ mquant ] ;
  v -> s . ac_pred = v -> acpred_plane [ mb_pos ] = get_bits1 ( gb ) ;
  mb_has_coeffs = idx_mbmode & 1 ;
  if ( mb_has_coeffs ) cbp = 1 + get_vlc2 ( & v -> s . gb , v -> cbpcy_vlc -> table , VC1_ICBPCY_VLC_BITS , 2 ) ;
@@ -47,11 +47,11 @@
  s -> dsp . put_signed_pixels_clamped ( s -> block [ i ] , s -> dest [ dst_idx ] + off , ( i & 4 ) ? s -> uvlinesize : s -> linesize ) ;
  }
  }
  else {
  s -> mb_intra = v -> is_intra [ s -> mb_x ] = 0 ;
- s -> current_picture . f . mb_type [ mb_pos + v -> mb_off ] = MB_TYPE_16x16 ;
+ s -> current_picture . mb_type [ mb_pos + v -> mb_off ] = MB_TYPE_16x16 ;
  for ( i = 0 ;
  i < 6 ;
  i ++ ) v -> mb_type [ 0 ] [ s -> block_index [ i ] ] = 0 ;
  if ( idx_mbmode <= 5 ) {
  dmv_x = dmv_y = pred_flag = 0 ;
@@ -82,11 +82,11 @@
  }
  if ( mb_has_coeffs ) cbp = 1 + get_vlc2 ( & v -> s . gb , v -> cbpcy_vlc -> table , VC1_CBPCY_P_VLC_BITS , 2 ) ;
  if ( cbp ) {
  GET_MQUANT ( ) ;
  }
- s -> current_picture . f . qscale_table [ mb_pos ] = mquant ;
+ s -> current_picture . qscale_table [ mb_pos ] = mquant ;
  if ( ! v -> ttmbf && cbp ) {
  ttmb = get_vlc2 ( gb , ff_vc1_ttmb_vlc [ v -> tt_index ] . table , VC1_TTMB_VLC_BITS , 2 ) ;
  }
  dst_idx = 0 ;
  for ( i = 0 ;
```

## reveal_clean_8497_13134
- **IDs**: `reveal:train:8497` -> `reveal:train:13134` | **func**: `main` | **project**: `chrome` | **sim**: 0.9589 | **n_edits**: 3 | **sig_changed**: False | **old_acc**: False (call_added)
```diff
--- reveal:train:8497
+++ reveal:train:13134
@@ -10,13 +10,14 @@
  string input = woff2 : : GetFileContent ( filename ) ;
  const uint8_t * input_data = reinterpret_cast < const uint8_t * > ( input . data ( ) ) ;
  size_t output_size = woff2 : : MaxWOFF2CompressedSize ( input_data , input . size ( ) ) ;
  string output ( output_size , 0 ) ;
  uint8_t * output_data = reinterpret_cast < uint8_t * > ( & output [ 0 ] ) ;
- if ( ! woff2 : : ConvertTTFToWOFF2 ( input_data , input . size ( ) , output_data , & output_size ) ) {
+ woff2 : : WOFF2Params params ;
+ if ( ! woff2 : : ConvertTTFToWOFF2 ( input_data , input . size ( ) , output_data , & output_size , params ) ) {
  fprintf ( stderr , "Compression failed.\n" ) ;
  return 1 ;
  }
  output . resize ( output_size ) ;
- woff2 : : SetFileContents ( outfilename , output ) ;
+ woff2 : : SetFileContents ( outfilename , output . begin ( ) , output . end ( ) ) ;
  return 0 ;
  }
```

## reveal_clean_8499_1575
- **IDs**: `reveal:train:8499` -> `reveal:train:1575` | **func**: `xsltAttrTemplateProcess` | **project**: `chrome` | **sim**: 0.9946 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (condition_strengthened)
```diff
--- reveal:train:8499
+++ reveal:train:1575
@@ -1,9 +1,9 @@
 xmlAttrPtr xsltAttrTemplateProcess ( xsltTransformContextPtr ctxt , xmlNodePtr target , xmlAttrPtr attr ) {
  const xmlChar * value ;
  xmlAttrPtr ret ;
- if ( ( ctxt == NULL ) || ( attr == NULL ) || ( target == NULL ) ) return ( NULL ) ;
+ if ( ( ctxt == NULL ) || ( attr == NULL ) || ( target == NULL ) || ( target -> type != XML_ELEMENT_NODE ) ) return ( NULL ) ;
  if ( attr -> type != XML_ATTRIBUTE_NODE ) return ( NULL ) ;
  # ifdef XSLT_REFACTORED if ( attr -> psvi == xsltXSLTAttrMarker ) return ( NULL ) ;
  # else if ( ( attr -> ns != NULL ) && xmlStrEqual ( attr -> ns -> href , XSLT_NAMESPACE ) ) return ( NULL ) ;
  # endif if ( attr -> children != NULL ) {
  if ( ( attr -> children -> type != XML_TEXT_NODE ) || ( attr -> children -> next != NULL ) ) {
```

## reveal_clean_8528_12793
- **IDs**: `reveal:train:8528` -> `reveal:train:12793` | **func**: `_ASCIIGetNextUChar` | **project**: `chrome` | **sim**: 0.9958 | **n_edits**: 1 | **sig_changed**: True | **old_acc**: False (qualifier_added)
- **before_sig**: `static UChar32 _ASCIIGetNextUChar ( UConverterToUnicodeArgs * pArgs , UErrorCode * pErrorCode )`
- **after_sig**: `static UChar32 U_CALLCONV _ASCIIGetNextUChar ( UConverterToUnicodeArgs * pArgs , UErrorCode * pErrorCode )`
```diff
--- reveal:train:8528
+++ reveal:train:12793
@@ -1,6 +1,6 @@
-static UChar32 _ASCIIGetNextUChar ( UConverterToUnicodeArgs * pArgs , UErrorCode * pErrorCode ) {
+static UChar32 U_CALLCONV _ASCIIGetNextUChar ( UConverterToUnicodeArgs * pArgs , UErrorCode * pErrorCode ) {
  const uint8_t * source ;
  uint8_t b ;
  source = ( const uint8_t * ) pArgs -> source ;
  if ( source < ( const uint8_t * ) pArgs -> sourceLimit ) {
  b = * source ++ ;
```

## reveal_clean_8533_6003
- **IDs**: `reveal:train:8533` -> `reveal:train:6003` | **func**: `roq_encode_init` | **project**: `debian` | **sim**: 0.9272 | **n_edits**: 4 | **sig_changed**: False | **old_acc**: True (condition_added)
```diff
--- reveal:train:8533
+++ reveal:train:6003
@@ -9,12 +9,16 @@
  if ( ( ( avctx -> width ) & ( avctx -> width - 1 ) ) || ( ( avctx -> height ) & ( avctx -> height - 1 ) ) ) av_log ( avctx , AV_LOG_ERROR , "Warning: dimensions not power of two\n" ) ;
  enc -> width = avctx -> width ;
  enc -> height = avctx -> height ;
  enc -> framesSinceKeyframe = 0 ;
  enc -> first_frame = 1 ;
- enc -> last_frame = & enc -> frames [ 0 ] ;
- enc -> current_frame = & enc -> frames [ 1 ] ;
+ enc -> last_frame = av_frame_alloc ( ) ;
+ enc -> current_frame = av_frame_alloc ( ) ;
+ if ( ! enc -> last_frame || ! enc -> current_frame ) {
+ roq_encode_end ( avctx ) ;
+ return AVERROR ( ENOMEM ) ;
+ }
  enc -> tmpData = av_malloc ( sizeof ( RoqTempdata ) ) ;
  enc -> this_motion4 = av_mallocz ( ( enc -> width * enc -> height / 16 ) * sizeof ( motion_vect ) ) ;
  enc -> last_motion4 = av_malloc ( ( enc -> width * enc -> height / 16 ) * sizeof ( motion_vect ) ) ;
  enc -> this_motion8 = av_mallocz ( ( enc -> width * enc -> height / 64 ) * sizeof ( motion_vect ) ) ;
  enc -> last_motion8 = av_malloc ( ( enc -> width * enc -> height / 64 ) * sizeof ( motion_vect ) ) ;
```

## reveal_clean_8542_5378
- **IDs**: `reveal:train:8542` -> `reveal:train:5378` | **func**: `ff_vdpau_h264_set_reference_frames` | **project**: `debian` | **sim**: 0.9894 | **n_edits**: 5 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:8542
+++ reveal:train:5378
@@ -13,29 +13,29 @@
  int ls = list ? 16 : h -> short_ref_count ;
  for ( i = 0 ;
  i < ls ;
  ++ i ) {
  pic = lp [ i ] ;
- if ( ! pic || ! pic -> f . reference ) continue ;
+ if ( ! pic || ! pic -> reference ) continue ;
  pic_frame_idx = pic -> long_ref ? pic -> pic_id : pic -> frame_num ;
  render_ref = ( struct vdpau_render_state * ) pic -> f . data [ 0 ] ;
  assert ( render_ref ) ;
  rf2 = & render -> info . h264 . referenceFrames [ 0 ] ;
  while ( rf2 != rf ) {
  if ( ( rf2 -> surface == render_ref -> surface ) && ( rf2 -> is_long_term == pic -> long_ref ) && ( rf2 -> frame_idx == pic_frame_idx ) ) break ;
  ++ rf2 ;
  }
  if ( rf2 != rf ) {
- rf2 -> top_is_reference |= ( pic -> f . reference & PICT_TOP_FIELD ) ? VDP_TRUE : VDP_FALSE ;
- rf2 -> bottom_is_reference |= ( pic -> f . reference & PICT_BOTTOM_FIELD ) ? VDP_TRUE : VDP_FALSE ;
+ rf2 -> top_is_reference |= ( pic -> reference & PICT_TOP_FIELD ) ? VDP_TRUE : VDP_FALSE ;
+ rf2 -> bottom_is_reference |= ( pic -> reference & PICT_BOTTOM_FIELD ) ? VDP_TRUE : VDP_FALSE ;
  continue ;
  }
  if ( rf >= & render -> info . h264 . referenceFrames [ H264_RF_COUNT ] ) continue ;
  rf -> surface = render_ref -> surface ;
  rf -> is_long_term = pic -> long_ref ;
- rf -> top_is_reference = ( pic -> f . reference & PICT_TOP_FIELD ) ? VDP_TRUE : VDP_FALSE ;
- rf -> bottom_is_reference = ( pic -> f . reference & PICT_BOTTOM_FIELD ) ? VDP_TRUE : VDP_FALSE ;
+ rf -> top_is_reference = ( pic -> reference & PICT_TOP_FIELD ) ? VDP_TRUE : VDP_FALSE ;
+ rf -> bottom_is_reference = ( pic -> reference & PICT_BOTTOM_FIELD ) ? VDP_TRUE : VDP_FALSE ;
  rf -> field_order_cnt [ 0 ] = pic -> field_poc [ 0 ] ;
  rf -> field_order_cnt [ 1 ] = pic -> field_poc [ 1 ] ;
  rf -> frame_idx = pic_frame_idx ;
  ++ rf ;
  }
```

## reveal_clean_8613_3309
- **IDs**: `reveal:train:8613` -> `reveal:train:3309` | **func**: `qtrle_decode_frame` | **project**: `debian` | **sim**: 0.9388 | **n_edits**: 4 | **sig_changed**: False | **old_acc**: True (bounds_check)
```diff
--- reveal:train:8613
+++ reveal:train:3309
@@ -3,13 +3,11 @@
  int header , start_line ;
  int height , row_ptr ;
  int has_palette = 0 ;
  int ret ;
  bytestream2_init ( & s -> g , avpkt -> data , avpkt -> size ) ;
- s -> frame . reference = 1 ;
- s -> frame . buffer_hints = FF_BUFFER_HINTS_VALID | FF_BUFFER_HINTS_PRESERVE | FF_BUFFER_HINTS_REUSABLE | FF_BUFFER_HINTS_READABLE ;
- if ( ( ret = avctx -> reget_buffer ( avctx , & s -> frame ) ) < 0 ) {
+ if ( ( ret = ff_reget_buffer ( avctx , & s -> frame ) ) < 0 ) {
  av_log ( s -> avctx , AV_LOG_ERROR , "reget_buffer() failed\n" ) ;
  return ret ;
  }
  if ( avpkt -> size < 8 ) goto done ;
  bytestream2_seek ( & s -> g , 4 , SEEK_SET ) ;
@@ -53,9 +51,9 @@
  s -> frame . palette_has_changed = 1 ;
  memcpy ( s -> pal , pal , AVPALETTE_SIZE ) ;
  }
  memcpy ( s -> frame . data [ 1 ] , s -> pal , AVPALETTE_SIZE ) ;
  }
- done : * got_frame = 1 ;
- * ( AVFrame * ) data = s -> frame ;
+ done : if ( ( ret = av_frame_ref ( data , & s -> frame ) ) < 0 ) return ret ;
+ * got_frame = 1 ;
  return avpkt -> size ;
  }
```

## reveal_clean_8639_2154
- **IDs**: `reveal:train:8639` -> `reveal:train:2154` | **func**: `parse_VariantCol` | **project**: `debian` | **sim**: 0.9471 | **n_edits**: 5 | **sig_changed**: True | **old_acc**: True (bounds_check)
- **before_sig**: `static int parse_VariantCol ( tvbuff_t * tvb , int offset , proto_tree * parent_tree , guint64 base_address , guint32 length _U_ , gboolean is_64bit , struct CRowVariant * variant `
- **after_sig**: `static int parse_VariantCol ( tvbuff_t * tvb , packet_info * pinfo , int offset , proto_tree * parent_tree , guint64 base_address , guint32 length _U_ , gboolean is_64bit , struct `
```diff
--- reveal:train:8639
+++ reveal:train:2154
@@ -1,8 +1,8 @@
-static int parse_VariantCol ( tvbuff_t * tvb , int offset , proto_tree * parent_tree , guint64 base_address , guint32 length _U_ , gboolean is_64bit , struct CRowVariant * variant , const char * fmt , ... ) {
+static int parse_VariantCol ( tvbuff_t * tvb , packet_info * pinfo , int offset , proto_tree * parent_tree , guint64 base_address , guint32 length _U_ , gboolean is_64bit , struct CRowVariant * variant , const char * fmt , ... ) {
  proto_tree * tree ;
- proto_item * item ;
+ proto_item * item , * ti_type ;
  va_list ap ;
  struct vtype_data * vt_type ;
  const char * modifier = "" , * txt ;
  int size ;
  guint16 vtype_high ;
@@ -10,11 +10,10 @@
  txt = wmem_strdup_vprintf ( wmem_packet_scope ( ) , fmt , ap ) ;
  va_end ( ap ) ;
  tree = proto_tree_add_subtree ( parent_tree , tvb , offset , 0 , ett_CRowVariant , & item , txt ) ;
  variant -> vtype = tvb_get_letohs ( tvb , offset ) ;
  vt_type = vType_get_type ( ( enum vType ) variant -> vtype ) ;
- DISSECTOR_ASSERT ( vt_type != NULL ) ;
  vtype_high = ( variant -> vtype & 0xFF00 ) ;
  if ( vtype_high ) {
  if ( vtype_high == VT_VECTOR ) {
  modifier = "|VT_VECTOR" ;
  }
@@ -23,21 +22,28 @@
  }
  else {
  modifier = "|Unknown, possibly error" ;
  }
  }
+ if ( vt_type == NULL ) {
+ ti_type = proto_tree_add_string ( tree , hf_mswsp_ctablecolumn_vtype , tvb , offset , 4 , "Unknown variant column type" ) ;
+ expert_add_info ( pinfo , ti_type , & ei_mswsp_invalid_variant_type ) ;
+ offset += 2 ;
+ THROW_FORMATTED ( ReportedBoundsError , "Unknown variant column type%s" , modifier ) ;
+ return offset ;
+ }
  proto_tree_add_string_format_value ( tree , hf_mswsp_rowvariant_vtype , tvb , offset , 2 , vt_type -> str , "%s%s" , vt_type -> str , modifier ) ;
  offset += 2 ;
  proto_tree_add_item ( tree , hf_mswsp_rowvariant_reserved1 , tvb , offset , 2 , ENC_LITTLE_ENDIAN ) ;
  variant -> reserved1 = tvb_get_letohs ( tvb , offset ) ;
  offset += 2 ;
  proto_tree_add_item ( tree , hf_mswsp_rowvariant_reserved2 , tvb , offset , 4 , ENC_LITTLE_ENDIAN ) ;
  variant -> reserved2 = tvb_get_letohl ( tvb , offset ) ;
  offset += 4 ;
  size = get_fixed_vtype_dataize ( ( enum vType ) ( variant -> vtype & 0x00FF ) ) ;
  if ( vtype_high == VT_VECTOR || vtype_high == VT_ARRAY ) {
- offset = parse_VariantColVector ( tvb , offset , tree , base_address , is_64bit , variant ) ;
+ offset = parse_VariantColVector ( tvb , offset , tree , base_address , is_64bit , variant , vt_type ) ;
  }
  else {
  wmem_strbuf_t * strbuf = wmem_strbuf_new ( wmem_packet_scope ( ) , "" ) ;
  if ( size != - 1 ) {
  const char * desc = vt_type -> str ;
```

## reveal_clean_8650_18085
- **IDs**: `reveal:train:8650` -> `reveal:train:18085` | **func**: `imc_decode_frame` | **project**: `debian` | **sim**: 0.9964 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:8650
+++ reveal:train:18085
@@ -8,11 +8,11 @@
  if ( buf_size < IMC_BLOCK_SIZE * avctx -> channels ) {
  av_log ( avctx , AV_LOG_ERROR , "frame too small!\n" ) ;
  return AVERROR_INVALIDDATA ;
  }
  frame -> nb_samples = COEFFS ;
- if ( ( ret = ff_get_buffer ( avctx , frame ) ) < 0 ) {
+ if ( ( ret = ff_get_buffer ( avctx , frame , 0 ) ) < 0 ) {
  av_log ( avctx , AV_LOG_ERROR , "get_buffer() failed\n" ) ;
  return ret ;
  }
  for ( i = 0 ;
  i < avctx -> channels ;
```

## reveal_clean_8655_6983
- **IDs**: `reveal:train:8655` -> `reveal:train:6983` | **func**: `process_blob` | **project**: `debian` | **sim**: 0.9286 | **n_edits**: 1 | **sig_changed**: True | **old_acc**: False (argument_changed)
- **before_sig**: `static struct object_list * * process_blob ( struct blob * blob , struct object_list * * p , struct name_path * path , const char * name )`
- **after_sig**: `static struct object_list * * process_blob ( struct blob * blob , struct object_list * * p )`
```diff
--- reveal:train:8655
+++ reveal:train:6983
@@ -1,6 +1,6 @@
-static struct object_list * * process_blob ( struct blob * blob , struct object_list * * p , struct name_path * path , const char * name ) {
+static struct object_list * * process_blob ( struct blob * blob , struct object_list * * p ) {
  struct object * obj = & blob -> object ;
  obj -> flags |= LOCAL ;
  if ( obj -> flags & ( UNINTERESTING | SEEN ) ) return p ;
  obj -> flags |= SEEN ;
  return add_one_object ( obj , p ) ;
```

## reveal_clean_8679_1363
- **IDs**: `reveal:train:8679` -> `reveal:train:1363` | **func**: `generate_psnr_packet` | **project**: `chrome` | **sim**: 0.893 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (bounds_check)
```diff
--- reveal:train:8679
+++ reveal:train:1363
@@ -9,7 +9,8 @@
  pkt . data . psnr . samples [ i ] = psnr . samples [ i ] ;
  pkt . data . psnr . sse [ i ] = psnr . sse [ i ] ;
  pkt . data . psnr . psnr [ i ] = psnr . psnr [ i ] ;
  }
  pkt . kind = VPX_CODEC_PSNR_PKT ;
- vpx_codec_pkt_list_add ( cpi -> output_pkt_list , & pkt ) ;
+ if ( is_two_pass_svc ( cpi ) ) cpi -> svc . layer_context [ cpi -> svc . spatial_layer_id ] . psnr_pkt = pkt . data . psnr ;
+ else vpx_codec_pkt_list_add ( cpi -> output_pkt_list , & pkt ) ;
  }
```

## reveal_clean_8704_14682
- **IDs**: `reveal:train:8704` -> `reveal:train:14682` | **func**: `tokenexec_continue` | **project**: `debian` | **sim**: 0.9846 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (call_added)
```diff
--- reveal:train:8704
+++ reveal:train:14682
@@ -1,8 +1,9 @@
 static int tokenexec_continue ( i_ctx_t * i_ctx_p , scanner_state * pstate , bool save ) {
- os_ptr op ;
+ os_ptr op = osp ;
  int code ;
+ make_null ( osp ) ;
  pop ( 1 ) ;
  again : check_estack ( 1 ) ;
  code = gs_scan_token ( i_ctx_p , ( ref * ) ( esp + 1 ) , pstate ) ;
  op = osp ;
  switch ( code ) {
```

## reveal_clean_8707_10438
- **IDs**: `reveal:train:8707` -> `reveal:train:10438` | **func**: `u_scanf_double_handler` | **project**: `chrome` | **sim**: 0.9812 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (statement_added)
```diff
--- reveal:train:8707
+++ reveal:train:10438
@@ -1,6 +1,8 @@
 static int32_t u_scanf_double_handler ( UFILE * input , u_scanf_spec_info * info , ufmt_args * args , const UChar * fmt , int32_t * fmtConsumed , int32_t * argConverted ) {
+ ( void ) fmt ;
+ ( void ) fmtConsumed ;
  int32_t len ;
  double num ;
  UNumberFormat * format ;
  int32_t parsePos = 0 ;
  int32_t skipped ;
```

## reveal_clean_8727_1029
- **IDs**: `reveal:train:8727` -> `reveal:train:1029` | **func**: `vp9_loop_filter_alloc` | **project**: `chrome` | **sim**: 0.9759 | **n_edits**: 2 | **sig_changed**: True | **old_acc**: False (argument_changed)
- **before_sig**: `void vp9_loop_filter_alloc ( VP9_COMMON * cm , VP9LfSync * lf_sync , int rows , int width )`
- **after_sig**: `void vp9_loop_filter_alloc ( VP9LfSync * lf_sync , VP9_COMMON * cm , int rows , int width )`
```diff
--- reveal:train:8727
+++ reveal:train:1029
@@ -1,6 +1,6 @@
-void vp9_loop_filter_alloc ( VP9_COMMON * cm , VP9LfSync * lf_sync , int rows , int width ) {
+void vp9_loop_filter_alloc ( VP9LfSync * lf_sync , VP9_COMMON * cm , int rows , int width ) {
  lf_sync -> rows = rows ;
  # if CONFIG_MULTITHREAD {
  int i ;
  CHECK_MEM_ERROR ( cm , lf_sync -> mutex_ , vpx_malloc ( sizeof ( * lf_sync -> mutex_ ) * rows ) ) ;
  for ( i = 0 ;
```

## reveal_clean_8765_1528
- **IDs**: `reveal:train:8765` -> `reveal:train:1528` | **func**: `sig_message_public` | **project**: `debian` | **sim**: 0.956 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (call_added)
```diff
--- reveal:train:8765
+++ reveal:train:1528
@@ -1,8 +1,9 @@
 static void sig_message_public ( SERVER_REC * server , const char * msg , const char * nick , const char * address , const char * target ) {
  CHANNEL_REC * channel ;
  int own ;
+ g_return_if_fail ( nick != NULL ) ;
  channel = channel_find ( server , target ) ;
  if ( channel != NULL ) {
  own = nick_match_msg ( channel , msg , server -> nick ) ;
  CHANNEL_LAST_MSG_ADD ( channel , nick , own ) ;
  }
```

## reveal_clean_8767_13578
- **IDs**: `reveal:train:8767` -> `reveal:train:13578` | **func**: `xan_wc3_copy_pixel_run` | **project**: `debian` | **sim**: 0.9781 | **n_edits**: 5 | **sig_changed**: True | **old_acc**: False (argument_changed)
- **before_sig**: `static inline void xan_wc3_copy_pixel_run ( XanContext * s , int x , int y , int pixel_count , int motion_x , int motion_y )`
- **after_sig**: `static inline void xan_wc3_copy_pixel_run ( XanContext * s , AVFrame * frame , int x , int y , int pixel_count , int motion_x , int motion_y )`
```diff
--- reveal:train:8767
+++ reveal:train:13578
@@ -1,17 +1,17 @@
-static inline void xan_wc3_copy_pixel_run ( XanContext * s , int x , int y , int pixel_count , int motion_x , int motion_y ) {
+static inline void xan_wc3_copy_pixel_run ( XanContext * s , AVFrame * frame , int x , int y , int pixel_count , int motion_x , int motion_y ) {
  int stride ;
  int line_inc ;
  int curframe_index , prevframe_index ;
  int curframe_x , prevframe_x ;
  int width = s -> avctx -> width ;
  unsigned char * palette_plane , * prev_palette_plane ;
  if ( y + motion_y < 0 || y + motion_y >= s -> avctx -> height || x + motion_x < 0 || x + motion_x >= s -> avctx -> width ) return ;
- palette_plane = s -> current_frame . data [ 0 ] ;
+ palette_plane = frame -> data [ 0 ] ;
  prev_palette_plane = s -> last_frame . data [ 0 ] ;
  if ( ! prev_palette_plane ) prev_palette_plane = palette_plane ;
- stride = s -> current_frame . linesize [ 0 ] ;
+ stride = frame -> linesize [ 0 ] ;
  line_inc = stride - width ;
  curframe_index = y * stride + x ;
  curframe_x = x ;
  prevframe_index = ( y + motion_y ) * stride + x + motion_x ;
  prevframe_x = x + motion_x ;
```

## reveal_clean_8798_9812
- **IDs**: `reveal:train:8798` -> `reveal:train:9812` | **func**: `decode_p_frame` | **project**: `debian` | **sim**: 0.9793 | **n_edits**: 4 | **sig_changed**: True | **old_acc**: False (argument_changed)
- **before_sig**: `static int decode_p_frame ( FourXContext * f , const uint8_t * buf , int length )`
- **after_sig**: `static int decode_p_frame ( FourXContext * f , AVFrame * frame , const uint8_t * buf , int length )`
```diff
--- reveal:train:8798
+++ reveal:train:9812
@@ -1,12 +1,12 @@
-static int decode_p_frame ( FourXContext * f , const uint8_t * buf , int length ) {
+static int decode_p_frame ( FourXContext * f , AVFrame * frame , const uint8_t * buf , int length ) {
  int x , y ;
  const int width = f -> avctx -> width ;
  const int height = f -> avctx -> height ;
  uint16_t * src = ( uint16_t * ) f -> last_picture -> data [ 0 ] ;
- uint16_t * dst = ( uint16_t * ) f -> current_picture -> data [ 0 ] ;
- const int stride = f -> current_picture -> linesize [ 0 ] >> 1 ;
+ uint16_t * dst = ( uint16_t * ) frame -> data [ 0 ] ;
+ const int stride = frame -> linesize [ 0 ] >> 1 ;
  unsigned int bitstream_size , bytestream_size , wordstream_size , extra , bytestream_offset , wordstream_offset ;
  if ( f -> version > 1 ) {
  extra = 20 ;
  bitstream_size = AV_RL32 ( buf + 8 ) ;
  wordstream_size = AV_RL32 ( buf + 12 ) ;
@@ -29,11 +29,11 @@
  init_get_bits ( & f -> gb , f -> bitstream_buffer , 8 * bitstream_size ) ;
  wordstream_offset = extra + bitstream_size ;
  bytestream_offset = extra + bitstream_size + wordstream_size ;
  bytestream2_init ( & f -> g2 , buf + wordstream_offset , length - wordstream_offset ) ;
  bytestream2_init ( & f -> g , buf + bytestream_offset , length - bytestream_offset ) ;
- init_mv ( f ) ;
+ init_mv ( f , frame -> linesize [ 0 ] ) ;
  for ( y = 0 ;
  y < height ;
  y += 8 ) {
  for ( x = 0 ;
  x < width ;
```

## reveal_clean_8822_166
- **IDs**: `reveal:train:8822` -> `reveal:train:166` | **func**: `ir2_decode_frame` | **project**: `debian` | **sim**: 0.9459 | **n_edits**: 5 | **sig_changed**: False | **old_acc**: False (condition_added)
```diff
--- reveal:train:8822
+++ reveal:train:166
@@ -3,14 +3,11 @@
  const uint8_t * buf = avpkt -> data ;
  int buf_size = avpkt -> size ;
  AVFrame * picture = data ;
  AVFrame * const p = & s -> picture ;
  int start , ret ;
- if ( p -> data [ 0 ] ) avctx -> release_buffer ( avctx , p ) ;
- p -> reference = 1 ;
- p -> buffer_hints = FF_BUFFER_HINTS_VALID | FF_BUFFER_HINTS_PRESERVE | FF_BUFFER_HINTS_REUSABLE ;
- if ( ( ret = avctx -> reget_buffer ( avctx , p ) ) < 0 ) {
+ if ( ( ret = ff_reget_buffer ( avctx , p ) ) < 0 ) {
  av_log ( s -> avctx , AV_LOG_ERROR , "reget_buffer() failed\n" ) ;
  return ret ;
  }
  start = 48 ;
  if ( start >= buf_size ) {
@@ -30,9 +27,9 @@
  else {
  if ( ( ret = ir2_decode_plane_inter ( s , avctx -> width , avctx -> height , s -> picture . data [ 0 ] , s -> picture . linesize [ 0 ] , ir2_luma_table ) ) < 0 ) return ret ;
  if ( ( ret = ir2_decode_plane_inter ( s , avctx -> width >> 2 , avctx -> height >> 2 , s -> picture . data [ 2 ] , s -> picture . linesize [ 2 ] , ir2_luma_table ) ) < 0 ) return ret ;
  if ( ( ret = ir2_decode_plane_inter ( s , avctx -> width >> 2 , avctx -> height >> 2 , s -> picture . data [ 1 ] , s -> picture . linesize [ 1 ] , ir2_luma_table ) ) < 0 ) return ret ;
  }
- * picture = s -> picture ;
+ if ( ( ret = av_frame_ref ( picture , & s -> picture ) ) < 0 ) return ret ;
  * got_frame = 1 ;
  return buf_size ;
  }
```

## reveal_clean_8841_14500
- **IDs**: `reveal:train:8841` -> `reveal:train:14500` | **func**: `kadm5_create_principal_3` | **project**: `debian` | **sim**: 0.9823 | **n_edits**: 3 | **sig_changed**: False | **old_acc**: False (null_check)
```diff
--- reveal:train:8841
+++ reveal:train:14500
@@ -12,15 +12,16 @@
  int new_n_ks_tuple = 0 ;
  krb5_key_salt_tuple * new_ks_tuple = NULL ;
  CHECK_HANDLE ( server_handle ) ;
  krb5_clear_error_message ( handle -> context ) ;
  check_1_6_dummy ( entry , mask , n_ks_tuple , ks_tuple , & password ) ;
+ if ( entry == NULL ) return EINVAL ;
  if ( ! ( mask & KADM5_PRINCIPAL ) || ( mask & KADM5_MOD_NAME ) || ( mask & KADM5_MOD_TIME ) || ( mask & KADM5_LAST_PWD_CHANGE ) || ( mask & KADM5_MKVNO ) || ( mask & KADM5_AUX_ATTRIBUTES ) || ( mask & KADM5_LAST_SUCCESS ) || ( mask & KADM5_LAST_FAILED ) || ( mask & KADM5_FAIL_AUTH_COUNT ) ) return KADM5_BAD_MASK ;
  if ( ( mask & KADM5_KEY_DATA ) && entry -> n_key_data != 0 ) return KADM5_BAD_MASK ;
+ if ( ( mask & KADM5_POLICY ) && entry -> policy == NULL ) return KADM5_BAD_MASK ;
  if ( ( mask & KADM5_POLICY ) && ( mask & KADM5_POLICY_CLR ) ) return KADM5_BAD_MASK ;
  if ( ( mask & ~ ALL_PRINC_MASK ) ) return KADM5_BAD_MASK ;
- if ( entry == NULL ) return EINVAL ;
  ret = kdb_get_entry ( handle , entry -> principal , & kdb , & adb ) ;
  switch ( ret ) {
  case KADM5_UNK_PRINC : break ;
  case 0 : kdb_free_entry ( handle , kdb , & adb ) ;
  return KADM5_DUP ;
```

## reveal_clean_8859_12573
- **IDs**: `reveal:train:8859` -> `reveal:train:12573` | **func**: `_appendVariantsToLanguageTag` | **project**: `chrome` | **sim**: 0.9973 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (cast_added)
```diff
--- reveal:train:8859
+++ reveal:train:12573
@@ -39,11 +39,11 @@
  * ( pVar + i ) != 0 ;
  i ++ ) {
  * ( pVar + i ) = uprv_tolower ( * ( pVar + i ) ) ;
  }
  if ( _isVariantSubtag ( pVar , - 1 ) ) {
- if ( uprv_strcmp ( pVar , POSIX_VALUE ) || len != uprv_strlen ( POSIX_VALUE ) ) {
+ if ( uprv_strcmp ( pVar , POSIX_VALUE ) || len != ( int32_t ) uprv_strlen ( POSIX_VALUE ) ) {
  var = ( VariantListEntry * ) uprv_malloc ( sizeof ( VariantListEntry ) ) ;
  if ( var == NULL ) {
  * status = U_MEMORY_ALLOCATION_ERROR ;
  break ;
  }
```

## reveal_clean_8879_10686
- **IDs**: `reveal:train:8879` -> `reveal:train:10686` | **func**: `dump_tablespaces` | **project**: `debian` | **sim**: 0.9957 | **n_edits**: 4 | **sig_changed**: False | **old_acc**: False (call_added)
```diff
--- reveal:train:8879
+++ reveal:train:10686
@@ -28,11 +28,11 @@
  }
  buf [ 0 ] = 0 ;
  while ( ( row = mysql_fetch_row ( tableres ) ) ) {
  if ( strcmp ( buf , row [ 0 ] ) != 0 ) first = 1 ;
  if ( first ) {
- print_comment ( md_result_file , 0 , "\n--\n-- Logfile group: %s\n--\n" , row [ 0 ] ) ;
+ print_comment ( md_result_file , 0 , "\n--\n-- Logfile group: %s\n--\n" , fix_for_comment ( row [ 0 ] ) ) ;
  fprintf ( md_result_file , "\nCREATE" ) ;
  }
  else {
  fprintf ( md_result_file , "\nALTER" ) ;
  }
@@ -65,11 +65,11 @@
  }
  buf [ 0 ] = 0 ;
  while ( ( row = mysql_fetch_row ( tableres ) ) ) {
  if ( strcmp ( buf , row [ 0 ] ) != 0 ) first = 1 ;
  if ( first ) {
- print_comment ( md_result_file , 0 , "\n--\n-- Tablespace: %s\n--\n" , row [ 0 ] ) ;
+ print_comment ( md_result_file , 0 , "\n--\n-- Tablespace: %s\n--\n" , fix_for_comment ( row [ 0 ] ) ) ;
  fprintf ( md_result_file , "\nCREATE" ) ;
  }
  else {
  fprintf ( md_result_file , "\nALTER" ) ;
  }
```

## reveal_clean_8910_2475
- **IDs**: `reveal:train:8910` -> `reveal:train:2475` | **func**: `decode_frame` | **project**: `debian` | **sim**: 0.9755 | **n_edits**: 4 | **sig_changed**: False | **old_acc**: False (call_removed)
```diff
--- reveal:train:8910
+++ reveal:train:2475
@@ -1,14 +1,12 @@
 static int decode_frame ( AVCodecContext * avctx , void * data , int * got_frame , AVPacket * avpkt ) {
  LOCOContext * const l = avctx -> priv_data ;
  const uint8_t * buf = avpkt -> data ;
  int buf_size = avpkt -> size ;
- AVFrame * const p = & l -> pic ;
+ AVFrame * const p = data ;
  int decoded , ret ;
- if ( p -> data [ 0 ] ) avctx -> release_buffer ( avctx , p ) ;
- p -> reference = 0 ;
- if ( ( ret = ff_get_buffer ( avctx , p ) ) < 0 ) {
+ if ( ( ret = ff_get_buffer ( avctx , p , 0 ) ) < 0 ) {
  av_log ( avctx , AV_LOG_ERROR , "get_buffer() failed\n" ) ;
  return ret ;
  }
  p -> key_frame = 1 ;
  switch ( l -> mode ) {
@@ -56,10 +54,9 @@
  buf_size -= decoded ;
  decoded = loco_decode_plane ( l , p -> data [ 0 ] + 3 , avctx -> width , avctx -> height , p -> linesize [ 0 ] , buf , buf_size , 4 ) ;
  break ;
  }
  * got_frame = 1 ;
- * ( AVFrame * ) data = l -> pic ;
  return buf_size ;
  buf_too_small : av_log ( avctx , AV_LOG_ERROR , "Input data too small.\n" ) ;
  return AVERROR ( EINVAL ) ;
  }
```

## reveal_clean_8926_17361
- **IDs**: `reveal:train:8926` -> `reveal:train:17361` | **func**: `action_setInverse` | **project**: `chrome` | **sim**: 0.9333 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (statement_added)
```diff
--- reveal:train:8926
+++ reveal:train:17361
@@ -1,5 +1,6 @@
 static UBool action_setInverse ( UBiDiTransform * pTransform , UErrorCode * pErrorCode ) {
+ ( void ) pErrorCode ;
  ubidi_setInverse ( pTransform -> pBidi , TRUE ) ;
  ubidi_setReorderingMode ( pTransform -> pBidi , UBIDI_REORDER_INVERSE_LIKE_DIRECT ) ;
  return FALSE ;
  }
```

## reveal_clean_8952_10080
- **IDs**: `reveal:train:8952` -> `reveal:train:10080` | **func**: `amrwb_decode_frame` | **project**: `debian` | **sim**: 0.9991 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:8952
+++ reveal:train:10080
@@ -15,11 +15,11 @@
  float hb_exc [ AMRWB_SFR_SIZE_16k ] ;
  float hb_samples [ AMRWB_SFR_SIZE_16k ] ;
  float hb_gain ;
  int sub , i , ret ;
  frame -> nb_samples = 4 * AMRWB_SFR_SIZE_16k ;
- if ( ( ret = ff_get_buffer ( avctx , frame ) ) < 0 ) {
+ if ( ( ret = ff_get_buffer ( avctx , frame , 0 ) ) < 0 ) {
  av_log ( avctx , AV_LOG_ERROR , "get_buffer() failed\n" ) ;
  return ret ;
  }
  buf_out = ( float * ) frame -> data [ 0 ] ;
  header_size = decode_mime_header ( ctx , buf ) ;
```

## reveal_clean_8963_2097
- **IDs**: `reveal:train:8963` -> `reveal:train:2097` | **func**: `pointerTOCEntryCount` | **project**: `chrome` | **sim**: 0.9888 | **n_edits**: 1 | **sig_changed**: True | **old_acc**: False (qualifier_added)
- **before_sig**: `static uint32_t pointerTOCEntryCount ( const UDataMemory * pData )`
- **after_sig**: `static uint32_t U_CALLCONV pointerTOCEntryCount ( const UDataMemory * pData )`
```diff
--- reveal:train:8963
+++ reveal:train:2097
@@ -1,4 +1,4 @@
-static uint32_t pointerTOCEntryCount ( const UDataMemory * pData ) {
+static uint32_t U_CALLCONV pointerTOCEntryCount ( const UDataMemory * pData ) {
  const PointerTOC * toc = ( PointerTOC * ) pData -> toc ;
  return ( uint32_t ) ( ( toc != NULL ) ? ( toc -> count ) : 0 ) ;
  }
```

## reveal_clean_8971_17902
- **IDs**: `reveal:train:8971` -> `reveal:train:17902` | **func**: `ucnv_toUnicode_UTF8_OFFSETS_LOGIC` | **project**: `chrome` | **sim**: 0.9991 | **n_edits**: 1 | **sig_changed**: True | **old_acc**: False (qualifier_added)
- **before_sig**: `static void ucnv_toUnicode_UTF8_OFFSETS_LOGIC ( UConverterToUnicodeArgs * args , UErrorCode * err )`
- **after_sig**: `static void U_CALLCONV ucnv_toUnicode_UTF8_OFFSETS_LOGIC ( UConverterToUnicodeArgs * args , UErrorCode * err )`
```diff
--- reveal:train:8971
+++ reveal:train:17902
@@ -1,6 +1,6 @@
-static void ucnv_toUnicode_UTF8_OFFSETS_LOGIC ( UConverterToUnicodeArgs * args , UErrorCode * err ) {
+static void U_CALLCONV ucnv_toUnicode_UTF8_OFFSETS_LOGIC ( UConverterToUnicodeArgs * args , UErrorCode * err ) {
  UConverter * cnv = args -> converter ;
  const unsigned char * mySource = ( unsigned char * ) args -> source ;
  UChar * myTarget = args -> target ;
  int32_t * myOffsets = args -> offsets ;
  int32_t offsetNum = 0 ;
```
