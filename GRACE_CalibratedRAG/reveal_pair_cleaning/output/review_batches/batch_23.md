# ReVeal Stage 1 Candidates — Batch 23/23 (n=11)

Review every pair strictly on actual code diff (`vulnerable_id` -> `patched_id`).

## reveal_clean_17854_14137
- **IDs**: `reveal:train:17854` -> `reveal:train:14137` | **func**: `configure_buffer_updates` | **project**: `chrome` | **sim**: 0.9492 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (bounds_check)
```diff
--- reveal:train:17854
+++ reveal:train:14137
@@ -25,9 +25,13 @@
  break ;
  default : assert ( 0 ) ;
  break ;
  }
  if ( is_two_pass_svc ( cpi ) ) {
+ if ( cpi -> svc . temporal_layer_id > 0 ) {
+ cpi -> refresh_last_frame = 0 ;
+ cpi -> refresh_golden_frame = 0 ;
+ }
  if ( cpi -> svc . layer_context [ cpi -> svc . spatial_layer_id ] . gold_ref_idx < 0 ) cpi -> refresh_golden_frame = 0 ;
  if ( cpi -> alt_ref_source == NULL ) cpi -> refresh_alt_ref_frame = 0 ;
  }
  }
```

## reveal_clean_17897_8976
- **IDs**: `reveal:train:17897` -> `reveal:train:8976` | **func**: `jbig2_set_bits` | **project**: `debian` | **sim**: 0.9756 | **n_edits**: 3 | **sig_changed**: True | **old_acc**: True (integer_type)
- **before_sig**: `static void jbig2_set_bits ( byte * line , int x0 , int x1 )`
- **after_sig**: `static void jbig2_set_bits ( byte * line , uint32_t x0 , uint32_t x1 )`
```diff
--- reveal:train:17897
+++ reveal:train:8976
@@ -1,7 +1,7 @@
-static void jbig2_set_bits ( byte * line , int x0 , int x1 ) {
- int a0 , a1 , b0 , b1 , a ;
+static void jbig2_set_bits ( byte * line , uint32_t x0 , uint32_t x1 ) {
+ uint32_t a0 , a1 , b0 , b1 , a ;
  a0 = x0 >> 3 ;
  a1 = x1 >> 3 ;
  b0 = x0 & 7 ;
  b1 = x1 & 7 ;
  if ( a0 == a1 ) {
```

## reveal_clean_17932_12979
- **IDs**: `reveal:train:17932` -> `reveal:train:12979` | **func**: `evhttp_maybe_add_content_length_header` | **project**: `chrome` | **sim**: 0.9846 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (constant_changed)
```diff
--- reveal:train:17932
+++ reveal:train:12979
@@ -1,7 +1,7 @@
 static void evhttp_maybe_add_content_length_header ( struct evkeyvalq * headers , long content_length ) {
  if ( evhttp_find_header ( headers , "Transfer-Encoding" ) == NULL && evhttp_find_header ( headers , "Content-Length" ) == NULL ) {
- char len [ 12 ] ;
+ char len [ 22 ] ;
  evutil_snprintf ( len , sizeof ( len ) , "%ld" , content_length ) ;
  evhttp_add_header ( headers , "Content-Length" , len ) ;
  }
  }
```

## reveal_clean_17961_16626
- **IDs**: `reveal:train:17961` -> `reveal:train:16626` | **func**: `decode_frame` | **project**: `debian` | **sim**: 0.9964 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:17961
+++ reveal:train:16626
@@ -20,11 +20,11 @@
  init_get_bits ( gb , s -> packet_buffer , avpkt -> size * 8 ) ;
  consumed = avpkt -> size ;
  skip_bits_long ( gb , 32 ) ;
  }
  frame -> nb_samples = s -> frame_len ;
- if ( ( ret = ff_get_buffer ( avctx , frame ) ) < 0 ) {
+ if ( ( ret = ff_get_buffer ( avctx , frame , 0 ) ) < 0 ) {
  av_log ( avctx , AV_LOG_ERROR , "get_buffer() failed\n" ) ;
  return ret ;
  }
  if ( decode_block ( s , ( float * * ) frame -> extended_data , avctx -> codec -> id == AV_CODEC_ID_BINKAUDIO_DCT ) ) {
  av_log ( avctx , AV_LOG_ERROR , "Incomplete packet\n" ) ;
```

## reveal_clean_18013_9987
- **IDs**: `reveal:train:18013` -> `reveal:train:9987` | **func**: `update_state_rt` | **project**: `chrome` | **sim**: 0.9503 | **n_edits**: 4 | **sig_changed**: False | **old_acc**: False (statement_added)
```diff
--- reveal:train:18013
+++ reveal:train:9987
@@ -1,14 +1,15 @@
 static void update_state_rt ( VP9_COMP * cpi , PICK_MODE_CONTEXT * ctx , int mi_row , int mi_col , int bsize ) {
  VP9_COMMON * const cm = & cpi -> common ;
  MACROBLOCK * const x = & cpi -> mb ;
  MACROBLOCKD * const xd = & x -> e_mbd ;
- MB_MODE_INFO * const mbmi = & xd -> mi [ 0 ] -> mbmi ;
+ MB_MODE_INFO * const mbmi = & xd -> mi [ 0 ] . src_mi -> mbmi ;
  const struct segmentation * const seg = & cm -> seg ;
- * ( xd -> mi [ 0 ] ) = ctx -> mic ;
+ * ( xd -> mi [ 0 ] . src_mi ) = ctx -> mic ;
+ xd -> mi [ 0 ] . src_mi = & xd -> mi [ 0 ] ;
  if ( ( cpi -> oxcf . aq_mode == CYCLIC_REFRESH_AQ ) && seg -> enabled ) {
- vp9_cyclic_refresh_update_segment ( cpi , & xd -> mi [ 0 ] -> mbmi , mi_row , mi_col , bsize , 1 ) ;
+ vp9_cyclic_refresh_update_segment ( cpi , & xd -> mi [ 0 ] . src_mi -> mbmi , mi_row , mi_col , bsize , 1 ) ;
  vp9_init_plane_quantizers ( cpi , x ) ;
  }
  if ( is_inter_block ( mbmi ) ) {
  vp9_update_mv_count ( cm , xd ) ;
  if ( cm -> interp_filter == SWITCHABLE ) {
```

## reveal_clean_18063_1942
- **IDs**: `reveal:train:18063` -> `reveal:train:1942` | **func**: `get_joining_type` | **project**: `chrome` | **sim**: 0.9841 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (call_target_changed)
```diff
--- reveal:train:18063
+++ reveal:train:1942
@@ -1,5 +1,5 @@
 static unsigned int get_joining_type ( hb_codepoint_t u , hb_unicode_general_category_t gen_cat ) {
  unsigned int j_type = joining_type ( u ) ;
  if ( likely ( j_type != JOINING_TYPE_X ) ) return j_type ;
- return ( FLAG ( gen_cat ) & ( FLAG ( HB_UNICODE_GENERAL_CATEGORY_NON_SPACING_MARK ) | FLAG ( HB_UNICODE_GENERAL_CATEGORY_ENCLOSING_MARK ) | FLAG ( HB_UNICODE_GENERAL_CATEGORY_FORMAT ) ) ) ? JOINING_TYPE_T : JOINING_TYPE_U ;
+ return ( FLAG_SAFE ( gen_cat ) & ( FLAG ( HB_UNICODE_GENERAL_CATEGORY_NON_SPACING_MARK ) | FLAG ( HB_UNICODE_GENERAL_CATEGORY_ENCLOSING_MARK ) | FLAG ( HB_UNICODE_GENERAL_CATEGORY_FORMAT ) ) ) ? JOINING_TYPE_T : JOINING_TYPE_U ;
  }
```

## reveal_clean_18098_8743
- **IDs**: `reveal:train:18098` -> `reveal:train:8743` | **func**: `vmmouse_get_data` | **project**: `debian` | **sim**: 0.9247 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (call_added)
```diff
--- reveal:train:18098
+++ reveal:train:8743
@@ -1,7 +1,8 @@
 void vmmouse_get_data ( uint32_t * data ) {
- CPUX86State * env = cpu_single_env ;
+ X86CPU * cpu = X86_CPU ( current_cpu ) ;
+ CPUX86State * env = & cpu -> env ;
  data [ 0 ] = env -> regs [ R_EAX ] ;
  data [ 1 ] = env -> regs [ R_EBX ] ;
  data [ 2 ] = env -> regs [ R_ECX ] ;
  data [ 3 ] = env -> regs [ R_EDX ] ;
  data [ 4 ] = env -> regs [ R_ESI ] ;
```

## reveal_clean_18101_13310
- **IDs**: `reveal:train:18101` -> `reveal:train:13310` | **func**: `vp3_draw_horiz_band` | **project**: `debian` | **sim**: 0.9812 | **n_edits**: 5 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:18101
+++ reveal:train:13310
@@ -11,14 +11,14 @@
  y -= h ;
  if ( ! s -> flipped_image ) {
  y = s -> avctx -> height - y - h ;
  }
  cy = y >> s -> chroma_y_shift ;
- offset [ 0 ] = s -> current_frame . linesize [ 0 ] * y ;
- offset [ 1 ] = s -> current_frame . linesize [ 1 ] * cy ;
- offset [ 2 ] = s -> current_frame . linesize [ 2 ] * cy ;
+ offset [ 0 ] = s -> current_frame . f -> linesize [ 0 ] * y ;
+ offset [ 1 ] = s -> current_frame . f -> linesize [ 1 ] * cy ;
+ offset [ 2 ] = s -> current_frame . f -> linesize [ 2 ] * cy ;
  for ( i = 3 ;
  i < AV_NUM_DATA_POINTERS ;
  i ++ ) offset [ i ] = 0 ;
  emms_c ( ) ;
- s -> avctx -> draw_horiz_band ( s -> avctx , & s -> current_frame , offset , y , 3 , h ) ;
+ s -> avctx -> draw_horiz_band ( s -> avctx , s -> current_frame . f , offset , y , 3 , h ) ;
  }
```

## reveal_clean_18134_6180
- **IDs**: `reveal:train:18134` -> `reveal:train:6180` | **func**: `qio_channel_websock_source_check` | **project**: `debian` | **sim**: 0.9861 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (variable_changed)
```diff
--- reveal:train:18134
+++ reveal:train:6180
@@ -2,10 +2,10 @@
  QIOChannelWebsockSource * wsource = ( QIOChannelWebsockSource * ) source ;
  GIOCondition cond = 0 ;
  if ( wsource -> wioc -> rawinput . offset || wsource -> wioc -> io_eof ) {
  cond |= G_IO_IN ;
  }
- if ( wsource -> wioc -> rawoutput . offset < QIO_CHANNEL_WEBSOCK_MAX_BUFFER ) {
+ if ( wsource -> wioc -> encoutput . offset < QIO_CHANNEL_WEBSOCK_MAX_BUFFER ) {
  cond |= G_IO_OUT ;
  }
  return cond & wsource -> condition ;
  }
```

## reveal_clean_18145_2122
- **IDs**: `reveal:train:18145` -> `reveal:train:2122` | **func**: `flic_decode_frame_8BPP` | **project**: `debian` | **sim**: 0.9821 | **n_edits**: 4 | **sig_changed**: False | **old_acc**: True (bounds_check)
```diff
--- reveal:train:18145
+++ reveal:train:2122
@@ -24,13 +24,11 @@
  int pixel_skip ;
  int pixel_countdown ;
  unsigned char * pixels ;
  unsigned int pixel_limit ;
  bytestream2_init ( & g2 , buf , buf_size ) ;
- s -> frame . reference = 1 ;
- s -> frame . buffer_hints = FF_BUFFER_HINTS_VALID | FF_BUFFER_HINTS_PRESERVE | FF_BUFFER_HINTS_REUSABLE ;
- if ( ( ret = avctx -> reget_buffer ( avctx , & s -> frame ) ) < 0 ) {
+ if ( ( ret = ff_reget_buffer ( avctx , & s -> frame ) ) < 0 ) {
  av_log ( avctx , AV_LOG_ERROR , "reget_buffer() failed\n" ) ;
  return ret ;
  }
  pixels = s -> frame . data [ 0 ] ;
  pixel_limit = s -> avctx -> height * s -> frame . linesize [ 0 ] ;
@@ -228,9 +226,9 @@
  memcpy ( s -> frame . data [ 1 ] , s -> palette , AVPALETTE_SIZE ) ;
  if ( s -> new_palette ) {
  s -> frame . palette_has_changed = 1 ;
  s -> new_palette = 0 ;
  }
+ if ( ( ret = av_frame_ref ( data , & s -> frame ) ) < 0 ) return ret ;
  * got_frame = 1 ;
- * ( AVFrame * ) data = s -> frame ;
  return buf_size ;
  }
```

## reveal_clean_18173_5251
- **IDs**: `reveal:train:18173` -> `reveal:train:5251` | **func**: `unescape_word` | **project**: `debian` | **sim**: 0.9595 | **n_edits**: 6 | **sig_changed**: False | **old_acc**: True (integer_type)
```diff
--- reveal:train:18173
+++ reveal:train:5251
@@ -1,14 +1,14 @@
 static char * unescape_word ( struct Curl_easy * data , const char * inputbuff ) {
  char * newp ;
  char * dictp ;
  char * ptr ;
- int len ;
+ size_t len ;
  char ch ;
  int olen = 0 ;
- newp = curl_easy_unescape ( data , inputbuff , 0 , & len ) ;
- if ( ! newp ) return NULL ;
+ CURLcode result = Curl_urldecode ( data , inputbuff , 0 , & newp , & len , FALSE ) ;
+ if ( ! newp || result ) return NULL ;
  dictp = malloc ( ( ( size_t ) len ) * 2 + 1 ) ;
  if ( dictp ) {
  for ( ptr = newp ;
  ( ch = * ptr ) != 0 ;
  ptr ++ ) {
```
